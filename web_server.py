import os
import aiohttp
from aiohttp import web
from texts import CARS

async def serve_webapp(request):
    return web.FileResponse("webapp/index.html")

async def api_web_booking(request):
    try:
        data = await request.json()
        raw_cars = data.get("cars", [])
        if isinstance(raw_cars, list):
            cart = {cid: 1 for cid in raw_cars if cid in CARS}
        elif isinstance(raw_cars, dict):
            cart = {cid: int(qty) for cid, qty in raw_cars.items() if cid in CARS and int(qty) > 0}
        else:
            cart = {}

        if not cart and CARS:
            cart = {next(iter(CARS)): 1}

        days = max(1, int(data.get("days", 1)))
        start_d = data.get("start_date") or data.get("start", "—")
        end_d = data.get("end_date") or data.get("end", "—")
        name = data.get("name", "Клиент с сайта")
        phone = data.get("phone", "—")
        payment = data.get("payment", "Наличные при получении")

        lines = []
        total = 0
        for cid, qty in cart.items():
            car = CARS[cid]
            title = car["name"]["ru"] if isinstance(car["name"], dict) else car["name"]
            price = car["price"] * qty * days
            total += price
            lines.append(f"• {title} ({qty} шт.) — {price:,} UZS".replace(",", " "))

        report = (
            f"🌐 НОВАЯ БРОНЬ С САЙТА / MINI APP\n\n"
            f"👤 Клиент: {name}\n"
            f"📞 Телефон: {phone}\n"
            f"📅 Даты: {start_d} → {end_d} ({days} дн.)\n"
            f"💳 Оплата: {payment}\n\n"
            f"🚘 Автомобили:\n" + "\n".join(lines) + "\n\n"
            f"💰 ИТОГО: {total:,} UZS".replace(",", " ")
        )

        bot = request.app.get("bot")
        admin_id = os.getenv("ADMIN_ID")
        if bot and admin_id:
            await bot.send_message(int(admin_id), report)

        resend_key = os.getenv("RESEND_API_KEY")
        admin_email = os.getenv("ADMIN_EMAIL")
        if resend_key and admin_email:
            dot = chr(46)
            api_url = f"https://api{dot}resend{dot}com/emails"
            async with aiohttp.ClientSession() as session:
                await session.post(
                    api_url,
                    headers={"Authorization": f"Bearer {resend_key}", "Content-Type": "application/json"},
                    json={
                        "from": f"RentCar <onboarding@resend{dot}dev>",
                        "to": [admin_email],
                        "subject": f"Новая бронь: {name}",
                        "text": report
                    }
                )

        return web.json_response({"ok": True})
    except Exception as e:
        return web.json_response({"ok": False, "error": str(e)}, status=500)

def create_web_app(bot=None):
    app = web.Application()
    if bot:
        app["bot"] = bot
    app.router.add_get("/", serve_webapp)
    app.router.add_post("/api/book", api_web_booking)
    if os.path.isdir("webapp/images"):
        app.router.add_static("/images", "webapp/images")
    return app
