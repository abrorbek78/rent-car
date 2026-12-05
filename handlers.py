import asyncio
import logging
import os
import re
from datetime import datetime, date
from email.message import EmailMessage

import aiosmtplib
from aiogram import Bot, Router
from aiogram.fsm.state import State, StatesGroup
from dotenv import load_dotenv

from texts import CARS

load_dotenv()

ADMIN_ID = int(os.getenv("ADMIN_ID", 0))
SITE_URL = os.getenv("SITE_URL", "https://example.com")
WEBAPP_URL = os.getenv("WEBAPP_URL", "")
PAYME_TOKEN = os.getenv("PAYME_TOKEN")
CLICK_TOKEN = os.getenv("CLICK_TOKEN")

SMTP_HOST = os.getenv("SMTP_HOST", "https://gmail.com").replace("https://", "").replace("http://", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", 465))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")

router = Router()
user_db = {}

class BookingStates(StatesGroup):
    waiting_for_start_date = State()
    waiting_for_end_date = State()
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_payment = State()

def get_user(user_id: int) -> dict:
    if user_id not in user_db:
        user_db[user_id] = {
            "lang": "ru",
            "cart": {},
            "start_date": "",
            "end_date": "",
            "days": 1,
            "name": "",
            "phone": ""
        }
    return user_db[user_id]

def validate_uz_phone(phone: str) -> str | None:
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    match = re.fullmatch(r"(?:\+?998)?(20|33|50|55|71|77|88|9[01345789])\d{7}", cleaned)
    if match:
        digits = re.sub(r"\D", "", cleaned)
        return f"+998{digits}" if len(digits) == 9 else f"+{digits}"
    return None

def parse_date(date_str: str) -> date | None:
    try:
        return datetime.strptime(date_str.strip(), "%d.%m.%Y").date()
    except ValueError:
        return None

import aiohttp, os
async def send_email_report(subject: str, body: str):
    key = os.getenv('RESEND_API_KEY')
    if not key or not ADMIN_EMAIL: return
    url = "https://api.resend.com/emails"
    headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
    payload = {'from': 'RentCar Bot <onboarding@resend.dev>', 'to': [ADMIN_EMAIL], 'subject': subject, 'text': body}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.post(url, json=payload, headers=headers) as r:
                if r.status in (200, 201): logging.info(f'Email успешно отправлен через Resend: {subject}')
                else: logging.error(f'Ошибка Resend: {await r.text()}')
    except Exception as e:
        logging.error(f'Ошибка Email API: {e}')
async def send_tg_report(bot: Bot, text: str):
    if not ADMIN_ID:
        return
    try:
        await asyncio.wait_for(
            bot.send_message(chat_id=ADMIN_ID, text=text),
            timeout=10
        )
        logging.info("Уведомление админу в ТГ отправлено!")
    except Exception as e:
        logging.error(f"Ошибка отправки админу в ТГ: {e}")

async def notify_admin_and_email(
    bot: Bot,
    source_info: str,
    user_data: dict,
    status_label: str,
    provider_name: str
):
    now_str = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    cars_list = []
    total_uzs = 0
    days = user_data.get("days", 1)

    for car_id in user_data["cart"]:
        car_name = CARS[car_id]["name"]["ru"]
        car_cost = CARS[car_id]["price"] * days
        total_uzs += car_cost
        cars_list.append(f"• {car_name} — {days} сут. ({car_cost:,} UZS)")

    cars_str = "\n".join(cars_list)
    dates_str = f"{user_data.get('start_date', '-')} — {user_data.get('end_date', '-')} ({days} сут.)"

    report_tg = (
        f"<b>{status_label}</b>\n\n"
        f"👤 <b>Клиент:</b> {user_data['name']}\n"
        f"🔗 <b>Источник:</b> {source_info}\n"
        f"📞 <b>Телефон:</b> {user_data['phone']}\n"
        f"📆 <b>Период аренды:</b> {dates_str}\n\n"
        f"🚘 <b>Автомобили:</b>\n{cars_str}\n\n"
        f"💰 <b>Сумма:</b> {total_uzs:,} UZS\n"
        f"💳 <b>Оплата:</b> {provider_name}\n"
        f"🕒 <b>Время заявки:</b> {now_str}"
    )
    asyncio.create_task(send_tg_report(bot, report_tg))
    clean_email = report_tg.replace("<b>", "").replace("</b>", "")
    asyncio.create_task(send_email_report(subject=f"{status_label}: {user_data['name']} ({total_uzs:,} UZS)", body=clean_email))
