import os
from aiohttp import web
from texts import CARS
from handlers import notify_admin_and_email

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

        if not cart:
            return web.json_response({"ok": False, "error": "Empty cart"}, status=400)

        days = max(1, int(data.get("days", 1)))
        start_d = data.get("start_date") or data.get("start", "—")
        end_d = data.get("end_date") or data.get("end", "—")

        user_data = {
            "name": data.get("name", "Клиент с сайта"),
            "phone": data.get("phone", "—"),
            "username": data.get("tg_user", "Web"),
            "dates": f"{start_d} -> {end_d}",
            "days": days,
            "payment": data.get("payment", "Наличные при получении"),
        }

        bot = request.app.get("bot")
        if bot:
            await notify_admin_and_email(bot, user_data, cart, status_label="🌐 БРОНЬ С САЙТА / MINI APP")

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
