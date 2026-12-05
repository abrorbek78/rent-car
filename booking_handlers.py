import json
from datetime import date
from aiogram import Bot, F
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    LabeledPrice,
    Message,
    PreCheckoutQuery,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
)
from texts import CARS, TEXTS
from handlers import (
    BookingStates,
    PAYME_TOKEN,
    CLICK_TOKEN,
    router,
    get_user,
    validate_uz_phone,
    parse_date,
    notify_admin_and_email,
)
from menu_handlers import menu_kb

@router.callback_query(F.data == "clear_cart")
async def clr_cart(cb: CallbackQuery):
    u = get_user(cb.from_user.id)
    u["cart"].clear()
    u["days"] = 1
    await cb.message.edit_text(TEXTS[u["lang"]]["cart_cleared"])
    await cb.answer()

@router.callback_query(F.data == "checkout")
async def checkout(cb: CallbackQuery, state: FSMContext):
    u = get_user(cb.from_user.id)
    if not u["cart"]:
        return await cb.answer(TEXTS[u["lang"]]["cart_empty"], show_alert=True)
    await state.set_state(BookingStates.waiting_for_start_date)
    await cb.message.answer(TEXTS[u["lang"]]["ask_start_date"], reply_markup=ReplyKeyboardRemove())
    await cb.answer()

@router.message(BookingStates.waiting_for_start_date)
async def s_date(m: Message, state: FSMContext):
    u = get_user(m.from_user.id)
    p = parse_date(m.text or "")
    if not p or p < date.today():
        return await m.answer(TEXTS[u["lang"]]["invalid_date"])
    u["start_date"] = p.strftime("%d.%m.%Y")
    await state.set_state(BookingStates.waiting_for_end_date)
    await m.answer(TEXTS[u["lang"]]["ask_end_date"])

@router.message(BookingStates.waiting_for_end_date)
async def e_date(m: Message, state: FSMContext):
    u = get_user(m.from_user.id)
    lang = u["lang"]
    ep, sp = parse_date(m.text or ""), parse_date(u["start_date"])
    if not ep or ep <= sp:
        return await m.answer(TEXTS[lang]["invalid_end_date"])
    u["days"], u["end_date"] = (ep - sp).days, ep.strftime("%d.%m.%Y")
    await m.answer(TEXTS[lang]["dates_confirmed"].format(start=u["start_date"], end=u["end_date"], days=u["days"]))
    await state.set_state(BookingStates.waiting_for_name)
    await m.answer(TEXTS[lang]["ask_name"])

@router.message(BookingStates.waiting_for_name)
async def p_name(m: Message, state: FSMContext):
    u = get_user(m.from_user.id)
    lang = u["lang"]
    u["name"] = (m.text or "").strip()
    kb = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=TEXTS[lang]["btn_send_phone"], request_contact=True)]], resize_keyboard=True, one_time_keyboard=True)
    await state.set_state(BookingStates.waiting_for_phone)
    await m.answer(TEXTS[lang]["ask_phone"], reply_markup=kb)

@router.message(BookingStates.waiting_for_phone)
async def p_phone(m: Message, state: FSMContext, bot: Bot):
    u = get_user(m.from_user.id)
    lang = u["lang"]
    ph = validate_uz_phone(m.contact.phone_number if m.contact else (m.text or ""))
    if not ph:
        return await m.answer(TEXTS[lang]["invalid_phone"])
    u["phone"] = ph
    await state.set_state(BookingStates.waiting_for_payment)
    un = f"@{m.from_user.username}" if m.from_user.username else "Нет username"
    await notify_admin_and_email(bot, f"Telegram Bot ({un}, ID: {m.from_user.id})", u, "⏳ ПРЕДВАРИТЕЛЬНАЯ ЗАЯВКА (ДО ОПЛАТЫ)", "Выбирает способ оплаты")
    await m.answer("✅", reply_markup=menu_kb(lang))
    pay_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 Payme", callback_data="pay_payme"), InlineKeyboardButton(text="💳 Click", callback_data="pay_click")],
        [InlineKeyboardButton(text=TEXTS[lang]["btn_cash"], callback_data="pay_cash")]
    ])
    await m.answer(TEXTS[lang]["choose_payment"], reply_markup=pay_kb)

@router.callback_query(BookingStates.waiting_for_payment, F.data == "pay_cash")
async def p_cash(cb: CallbackQuery, state: FSMContext, bot: Bot):
    u = get_user(cb.from_user.id)
    un = f"@{cb.from_user.username}" if cb.from_user.username else "Нет username"
    await notify_admin_and_email(bot, f"Telegram Bot ({un}, ID: {cb.from_user.id})", u, "💵 ПОДТВЕРЖДЕННАЯ БРОНЬ (НАЛИЧНЫЕ)", "Наличными при получении")
    await cb.message.edit_text(TEXTS[u["lang"]]["cash_success"])
    u["cart"].clear()
    u["days"] = 1
    await state.clear()
    await cb.answer()

@router.callback_query(BookingStates.waiting_for_payment, F.data.in_(["pay_payme", "pay_click"]))
async def s_inv(cb: CallbackQuery, bot: Bot):
    prov = cb.data.split("_")[1]
    u = get_user(cb.from_user.id)
    lang, t, days = u["lang"], TEXTS[u["lang"]], u.get("days", 1)
    prices = [LabeledPrice(label=f"{CARS[cid]['name'][lang]} ({days} d.)", amount=CARS[cid]["price"] * days * 100) for cid in u["cart"]]
    await bot.send_invoice(
        chat_id=cb.from_user.id, title=t["invoice_title"],
        description=t["invoice_desc"].format(name=u["name"], start=u.get("start_date", ""), end=u.get("end_date", "")),
        payload=f"rent_{prov}_{cb.from_user.id}", provider_token=PAYME_TOKEN if prov == "payme" else CLICK_TOKEN,
        currency="UZS", prices=prices
    )
    await cb.answer()

@router.pre_checkout_query()
async def pre_chk(q: PreCheckoutQuery, bot: Bot):
    await bot.answer_pre_checkout_query(q.id, ok=True)

@router.message(F.successful_payment)
async def ok_pay(m: Message, state: FSMContext, bot: Bot):
    u = get_user(m.from_user.id)
    prov = "Payme" if "payme" in m.successful_payment.invoice_payload else "Click"
    un = f"@{m.from_user.username}" if m.from_user.username else "Нет username"
    await m.answer(TEXTS[u["lang"]]["pay_success"], reply_markup=menu_kb(u["lang"]))
    await notify_admin_and_email(bot, f"Telegram Bot ({un}, ID: {m.from_user.id})", u, "✅ БРОНЬ ОПЛАЧЕНА ОНЛАЙН", prov)
    u["cart"].clear()
    u["days"] = 1
    await state.clear()

@router.message(F.web_app_data)
async def wa_data(m: Message, state: FSMContext, bot: Bot):
    d = json.loads(m.web_app_data.data)
    u = get_user(m.from_user.id)
    lang = u["lang"]
    u.update({"cart": {d["car_id"]: 1}, "days": d["days"], "start_date": d["start_date"], "end_date": d["end_date"], "name": d["name"], "phone": d["phone"]})
    un = f"@{m.from_user.username}" if m.from_user.username else "Нет username"
    src = f"Telegram Mini App ({un}, ID: {m.from_user.id})"
    if d["payment"] == "cash":
        await notify_admin_and_email(bot, src, u, "💵 БРОНЬ ИЗ MINI APP (НАЛИЧНЫЕ)", "Наличными при получении")
        await m.answer(TEXTS[lang]["cash_success"], reply_markup=menu_kb(lang))
        u["cart"].clear()
    else:
        await notify_admin_and_email(bot, src, u, "⏳ ЗАЯВКА ИЗ MINI APP (ОЖИДАЕТ ОПЛАТУ)", d["payment"].upper())
        await state.set_state(BookingStates.waiting_for_payment)
        pay_kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="💳 Payme", callback_data="pay_payme"), InlineKeyboardButton(text="💳 Click", callback_data="pay_click")]])
        await m.answer(TEXTS[lang]["choose_payment"], reply_markup=pay_kb)