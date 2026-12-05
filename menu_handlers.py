from aiogram import F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery, FSInputFile,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    Message,
    ReplyKeyboardMarkup,
    WebAppInfo,
)
from texts import CARS, TEXTS
from handlers import SITE_URL, WEBAPP_URL, router, get_user

def lang_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang_uz"),
        InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
        InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
    ]])

def menu_kb(lang: str) -> ReplyKeyboardMarkup:
    t = TEXTS[lang]
    rows = [[KeyboardButton(text=t["btn_catalog"]), KeyboardButton(text=t["btn_cart"])]]
    if WEBAPP_URL.startswith("https://"):
        rows.append([KeyboardButton(text=t["btn_webapp"], web_app=WebAppInfo(url=WEBAPP_URL))])
    rows.append([KeyboardButton(text=t["btn_lang"])])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

@router.message(CommandStart())
async def cmd_start(m: Message, state: FSMContext):
    await state.clear()
    get_user(m.from_user.id)
    await m.answer("🇺🇿 Tilni tanlang / 🇷🇺 Выберите язык / 🇬🇧 Choose language:", reply_markup=lang_kb())

@router.callback_query(F.data.startswith("lang_"))
async def set_lang(cb: CallbackQuery):
    lang = cb.data.split("_")[1]
    get_user(cb.from_user.id)["lang"] = lang
    t = TEXTS[lang]
    await cb.message.delete()
    await cb.message.answer(t["menu_title"], reply_markup=menu_kb(lang))
    site_kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=t["btn_site"], url=SITE_URL)]])
    await cb.message.answer("👇", reply_markup=site_kb)
    await cb.answer()

@router.message(F.text.in_([TEXTS["uz"]["btn_lang"], TEXTS["ru"]["btn_lang"], TEXTS["en"]["btn_lang"]]))
async def ch_lang(m: Message, state: FSMContext):
    await cmd_start(m, state)

@router.message(F.text.in_([TEXTS["uz"]["btn_catalog"], TEXTS["ru"]["btn_catalog"], TEXTS["en"]["btn_catalog"]]))
async def catalog(m: Message):
    lang = get_user(m.from_user.id)["lang"]
    for cid, car in CARS.items():
        cap = f"🚘 <b>{car['name'][lang]}</b>\nℹ️ {car['desc'][lang]}\n💵 <b>{car['price']:,} UZS</b> / 24h"
        kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=TEXTS[lang]["btn_add_cart"], callback_data=f"add_{cid}")]])
        await m.answer_photo(photo=FSInputFile(car["photo"]) if not car["photo"].startswith("http") else car["photo"], caption=cap, reply_markup=kb)

@router.callback_query(F.data.startswith("add_"))
async def add_cart(cb: CallbackQuery):
    u = get_user(cb.from_user.id)
    u["cart"][cb.data.split("_", 1)[1]] = 1
    await cb.answer(TEXTS[u["lang"]]["added_to_cart"])

@router.message(F.text.in_([TEXTS["uz"]["btn_cart"], TEXTS["ru"]["btn_cart"], TEXTS["en"]["btn_cart"]]))
async def cart(m: Message):
    u = get_user(m.from_user.id)
    lang, t = u["lang"], TEXTS[u["lang"]]
    if not u["cart"]:
        return await m.answer(t["cart_empty"])
    days, text, total = u.get("days", 1), t["cart_header"], 0
    for cid in u["cart"]:
        sub = CARS[cid]["price"] * days
        total += sub
        text += t["cart_item"].format(name=CARS[cid]['name'][lang], days=days, price=CARS[cid]['price'], total=sub)
    text += t["cart_total"].format(total=total)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t["btn_checkout"], callback_data="checkout")],
        [InlineKeyboardButton(text=t["btn_clear_cart"], callback_data="clear_cart")]
    ])
    await m.answer(text, reply_markup=kb)