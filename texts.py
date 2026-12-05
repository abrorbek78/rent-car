CARS = {
    "car_1": {
        "price": 350000,
        "photo": "webapp/images/cobalt.jpg",
        "name": {
            "uz": "Chevrolet Cobalt AT",
            "ru": "Chevrolet Cobalt AT",
            "en": "Chevrolet Cobalt AT"
        },
        "desc": {
            "uz": "2023-yil, avtomat, konditsioner, benzin/propan. Kunlik ijara.",
            "ru": "2023 г.в., автомат, кондиционер, бензин/пропан. Аренда за 1 сутки.",
            "en": "2023, automatic, A/C, petrol/propane. Daily rental rate."
        }
    },
    "car_2": {
        "price": 600000,
        "photo": "webapp/images/malibu.jpg",
        "name": {
            "uz": "Chevrolet Malibu 2 Turbo",
            "ru": "Chevrolet Malibu 2 Turbo",
            "en": "Chevrolet Malibu 2 Turbo"
        },
        "desc": {
            "uz": "2022-yil, biznes klass, panorama lyuk, 2.0 Turbo. Kunlik ijara.",
            "ru": "2022 г.в., бизнес-класс, панорамный люк, 2.0 Turbo. Аренда за 1 сутки.",
            "en": "2022, business class, panoramic sunroof, 2.0 Turbo. Daily rental rate."
        }
    },
    "car_3": {
        "price": 1200000,
        "photo": "webapp/images/k5.jpg",
        "name": {
            "uz": "Kia K5 GT-Line",
            "ru": "Kia K5 GT-Line",
            "en": "Kia K5 GT-Line"
        },
        "desc": {
            "uz": "2024-yil, maksimal komplektatsiya, 360° kamera. Kunlik ijara.",
            "ru": "2024 г.в., максимальная комплектация, камеры 360°. Аренда за 1 сутки.",
            "en": "2024, full option, 360° camera. Daily rental rate."
        }
    }
}

TEXTS = {
    "uz": {
        "menu_title": "Asosiy menyu. Kerakli bo'limni tanlang:",
        "btn_catalog": "🚘 Avtopark (Katalog)",
        "btn_webapp": "📱 Mini-ilova (Veb-katalog)",
        "btn_cart": "🛒 Savatcha",
        "btn_site": "🌐 Saytga o'tish",
        "btn_lang": "🌍 Tilni o'zgartirish",
        "btn_add_cart": "➕ Savatchaga qo'shish",
        "added_to_cart": "✅ Avtomobil savatchaga qo'shildi!",
        "cart_empty": "🛒 Sizning savatchangiz bo'sh. Avtoparkdan mashina tanlang.",
        "cart_header": "🛒 <b>Sizning ijara savatchangiz:</b>\n\n",
        "cart_item": "▪️ {name} — {days} kun x {price:,} = <b>{total:,} UZS</b>\n",
        "cart_total": "\n💰 <b>Jami to'lov: {total:,} UZS</b>",
        "btn_checkout": "✅ Band qilish (Rasmiylashtirish)",
        "btn_clear_cart": "🗑 Savatchani tozalash",
        "cart_cleared": "Savatcha tozalandi.",
        "ask_start_date": "📅 Ijara <b>BOSHLANISH</b> sanasini kiriting (Format: <code>KK.OO.YYYY</code>, masalan: <code>15.12.2026</code>):",
        "ask_end_date": "📅 Ijara <b>TUGASH</b> sanasini kiriting (Format: <code>KK.OO.YYYY</code>, masalan: <code>18.12.2026</code>):",
        "invalid_date": "❌ Noto'g'ri sana! Bugungi kundan oldingi sanani kiritib bo'lmaydi. Format: <code>KK.OO.YYYY</code>",
        "invalid_end_date": "❌ Tugash sanasi boshlanish sanasidan keyin bo'lishi kerak! Qayta kiriting:",
        "dates_confirmed": "📆 Muddat: <b>{start} — {end}</b> ({days} kun). Narx qayta hisoblandi!",
        "ask_name": "✍️ Iltimos, <b>Ism va Familiyangizni</b> kiriting:",
        "ask_phone": "📞 O'zbekiston telefon raqamingizni kiriting (<code>+998901234567</code>) yoki tugmani bosing:",
        "btn_send_phone": "📱 Raqamni yuborish",
        "invalid_phone": "❌ Xato format! Raqam <b>+998</b> bilan boshlanishi kerak (Masalan: +998901234567):",
        "choose_payment": "💳 To'lov usulini tanlang:",
        "btn_cash": "💵 Naqd pul (Olish vaqtida)",
        "invoice_title": "Avtomobil ijarasi to'lovi",
        "invoice_desc": "Mijoz: {name} | Muddat: {start} - {end}",
        "pay_success": "🎉 <b>To'lov muvaffaqiyatli amalga oshirildi!</b>\nMenejerimiz tez orada siz bilan bog'lanadi.",
        "cash_success": "✅ <b>Arizangiz qabul qilindi (Naqd to'lov)!</b>\nAvtomobilni olish vaqtida to'lov qilasiz. Menejerimiz siz bilan bog'lanadi."
},
    "ru": {
        "menu_title": "Главное меню. Выберите нужный раздел:",
        "btn_catalog": "🚘 Автопарк (Каталог)",
        "btn_webapp": "📱 Мини-приложение (Сайт)",
        "btn_cart": "🛒 Корзина",
        "btn_site": "🌐 Перейти на сайт",
        "btn_lang": "🌍 Сменить язык",
        "btn_add_cart": "➕ Выбрать авто",
        "added_to_cart": "✅ Автомобиль добавлен в корзину!",
        "cart_empty": "🛒 Ваша корзина пуста. Выберите авто в каталоге.",
        "cart_header": "🛒 <b>Ваша корзина аренды:</b>\n\n",
        "cart_item": "▪️ {name} — {days} дн. x {price:,} = <b>{total:,} UZS</b>\n",
        "cart_total": "\n💰 <b>Итого к оплате: {total:,} UZS</b>",
        "btn_checkout": "✅ Оформить бронирование",
        "btn_clear_cart": "🗑 Очистить корзину",
        "cart_cleared": "Корзина очищена.",
        "ask_start_date": "📅 Введите дату <b>НАЧАЛА</b> аренды (Формат: <code>ДД.ММ.ГГГГ</code>, например: <code>15.12.2026</code>):",
        "ask_end_date": "📅 Введите дату <b>ОКОНЧАНИЯ</b> аренды (Формат: <code>ДД.ММ.ГГГГ</code>, например: <code>18.12.2026</code>):",
        "invalid_date": "❌ Неверная дата или дата в прошлом! Используйте формат <code>ДД.ММ.ГГГГ</code>:",
        "invalid_end_date": "❌ Дата окончания должна быть позже даты начала аренды! Попробуйте снова:",
        "dates_confirmed": "📆 Период: <b>{start} — {end}</b> ({days} сут.). Стоимость пересчитана!",
        "ask_name": "✍️ Пожалуйста, введите ваши <b>Имя и Фамилию</b>:",
        "ask_phone": "📞 Введите узбекский номер телефона (<code>+998901234567</code>) или нажмите кнопку ниже:",
        "btn_send_phone": "📱 Отправить мой номер",
        "invalid_phone": "❌ Неверный формат! Номер должен начинаться с <b>+998</b> (Пример: +998901234567):",
        "choose_payment": "💳 Выберите способ оплаты:",
        "btn_cash": "💵 Наличными при получении",
        "invoice_title": "Оплата аренды авто",
        "invoice_desc": "Клиент: {name} | Срок: {start} - {end}",
        "pay_success": "🎉 <b>Оплата прошла успешно!</b>\nВаша бронь подтверждена, менеджер свяжется с вами.",
        "cash_success": "✅ <b>Бронь подтверждена (Оплата наличными)!</b>\nОплата производится при передаче авто. Менеджер скоро свяжется с вами."
    },
    "en": {
        "menu_title": "Main menu. Choose an option:",
        "btn_catalog": "🚘 Fleet (Catalog)",
        "btn_webapp": "📱 Mini App (Web Catalog)",
        "btn_cart": "🛒 Cart",
        "btn_site": "🌐 Visit Website",
        "btn_lang": "🌍 Change Language",
        "btn_add_cart": "➕ Select Car",
        "added_to_cart": "✅ Car added to your rental cart!",
        "cart_empty": "🛒 Your cart is empty. Pick a car from the catalog.",
        "cart_header": "🛒 <b>Your Rental Cart:</b>\n\n",
        "cart_item": "▪️ {name} — {days} d. x {price:,} = <b>{total:,} UZS</b>\n",
        "cart_total": "\n💰 <b>Total amount: {total:,} UZS</b>",
        "btn_checkout": "✅ Book Now (Checkout)",
        "btn_clear_cart": "🗑 Clear Cart",
        "cart_cleared": "Cart cleared.",
        "ask_start_date": "📅 Enter rental <b>START</b> date (Format: <code>DD.MM.YYYY</code>, e.g., <code>15.12.2026</code>):",
        "ask_end_date": "📅 Enter rental <b>END</b> date (Format: <code>DD.MM.YYYY</code>, e.g., <code>18.12.2026</code>):",
        "invalid_date": "❌ Invalid date or date in the past! Use format <code>DD.MM.YYYY</code>:",
        "invalid_end_date": "❌ End date must be after the start date! Try again:",
        "dates_confirmed": "📆 Period: <b>{start} — {end}</b> ({days} days). Price updated!",
        "ask_name": "✍️ Please enter your <b>Full Name</b>:",
        "ask_phone": "📞 Enter your Uzbekistan phone number (<code>+998901234567</code>) or tap the button:",
        "btn_send_phone": "📱 Share Phone Number",
        "invalid_phone": "❌ Invalid format! Must start with <b>+998</b> (e.g., +998901234567):",
"choose_payment": "💳 Choose payment method:",
        "btn_cash": "💵 Cash on pickup",
        "invoice_title": "Car Rental Payment",
        "invoice_desc": "Client: {name} | Dates: {start} - {end}",
        "pay_success": "🎉 <b>Payment successful!</b>\nYour booking is confirmed, our manager will contact you shortly.",
        "cash_success": "✅ <b>Booking confirmed (Cash payment)!</b>\nYou will pay upon vehicle pickup. Our manager will contact you soon."
    }
}