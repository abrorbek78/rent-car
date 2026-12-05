from aiohttp import web
from aiogram import Bot
from handlers import notify_admin_and_email


async def serve_webapp(request):
    return web.FileResponse("webapp/index.html")


def create_web_app(bot: Bot) -> web.Application:
    async def api_web_booking(request):
        data = await request.json()
        web_user_data = {
            "cart": {data["car_id"]: 1},
            "days": data["days"],
            "start_date": data["start_date"],
            "end_date": data["end_date"],
            "name": data["name"],
            "phone": data["phone"]
        }
        await notify_admin_and_email(
            bot=bot,
            source_info="Веб-сайт в браузере",
            user_data=web_user_data,
            status_label="🌐 ЗАЯВКА С ВЕБ-САЙТА",
            provider_name=data["payment"].upper()
        )
        return web.json_response({"status": "ok"})

    app = web.Application()
    app.router.add_get("/", serve_webapp)
    app.router.add_post("/api/book", api_web_booking)
    app.router.add_static("/images", "webapp/images")
    return app