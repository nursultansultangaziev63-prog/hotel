from django import template

register = template.Library()

TRANSLATIONS = {
    "site_name": {
        "ru": "Отель Paradise",
        "ky": "Paradise мейманканасы",
        "en": "Hotel Paradise",
    },
    "nav_rooms": {"ru": "Номера", "ky": "Бөлмөлөр", "en": "Rooms"},
    "nav_about": {"ru": "О нас", "ky": "Биз жөнүндө", "en": "About"},
    "nav_contact": {"ru": "Контакты", "ky": "Байланыш", "en": "Contact"},
    "nav_cart": {"ru": "Корзина", "ky": "Себет", "en": "Cart"},
    "language": {"ru": "Язык", "ky": "Тил", "en": "Language"},
    "all_rights_reserved": {
        "ru": "Все права защищены.",
        "ky": "Бардык укуктар корголгон.",
        "en": "All rights reserved.",
    },
    "our_rooms": {"ru": "Наши номера", "ky": "Биздин бөлмөлөр", "en": "Our Rooms"},
    "room": {"ru": "Номер:", "ky": "Бөлмө:", "en": "Room:"},
    "room_with_number": {
        "ru": "Номер {number}",
        "ky": "Бөлмө {number}",
        "en": "Room {number}",
    },
    "book_room_with_number": {
        "ru": "Бронирование номера {number}",
        "ky": "Бөлмө {number} брондоо",
        "en": "Book Room {number}",
    },
    "room_placeholder": {"ru": "Фото номера", "ky": "Бөлмөнүн сүрөтү", "en": "Room image"},
    "per_night": {"ru": "/ ночь", "ky": "/ түн", "en": "/ night"},
    "view_details": {"ru": "Подробнее", "ky": "Толук маалымат", "en": "View Details"},
    "add_to_cart": {"ru": "В корзину", "ky": "Себетке", "en": "Add to Cart"},
    "description": {"ru": "Описание", "ky": "Сыпаттама", "en": "Description"},
    "default_room_description": {
        "ru": "Оцените комфорт и уют в нашем стильном номере. Он идеально подходит для отдыха и деловых поездок и предлагает современные удобства.",
        "ky": "Стилдүү бөлмөбүздө ыңгайлуулукту жана тынч эс алууну сезиңиз. Бул бөлмө эс алуу жана иш сапарлары үчүн ылайыктуу, бардык заманбап шарттар бар.",
        "en": "Experience comfort and luxury in our beautifully appointed room with modern amenities.",
    },
    "amenities": {"ru": "Удобства", "ky": "Ыңгайлуулуктар", "en": "Amenities"},
    "amenity_king_bed": {"ru": "Кровать king-size", "ky": "King-size керебет", "en": "King Size Bed"},
    "amenity_wifi": {"ru": "Бесплатный Wi-Fi", "ky": "Акысыз Wi-Fi", "en": "Free Wi-Fi"},
    "amenity_ac": {"ru": "Кондиционер", "ky": "Кондиционер", "en": "Air Conditioning"},
    "amenity_tv": {"ru": "Смарт ТВ", "ky": "Смарт ТВ", "en": "Smart TV"},
    "amenity_bathroom": {"ru": "Собственная ванная", "ky": "Жеке жуунуучу бөлмө", "en": "Private Bathroom"},
    "amenity_coffee": {"ru": "Кофемашина", "ky": "Кофе даярдагыч", "en": "Coffee Maker"},
    "amenity_toiletries": {
        "ru": "Туалетные принадлежности",
        "ky": "Гигиеналык каражаттар",
        "en": "Toiletries",
    },
    "amenity_safe": {"ru": "Сейф", "ky": "Сейф", "en": "Safe Box"},
    "available": {"ru": "Доступен", "ky": "Бош", "en": "Available"},
    "occupied": {"ru": "Занят", "ky": "Бош эмес", "en": "Occupied"},
    "book_now": {"ru": "Забронировать", "ky": "Брондоо", "en": "Book Now"},
    "not_available": {"ru": "Недоступно", "ky": "Жеткиликсиз", "en": "Not Available"},
    "complete_booking": {
        "ru": "Оформление бронирования",
        "ky": "Брондоону бүтүрүү",
        "en": "Complete Your Booking",
    },
    "guest_information": {"ru": "Данные гостя", "ky": "Конок тууралуу маалымат", "en": "Guest Information"},
    "first_name": {"ru": "Имя", "ky": "Аты", "en": "First Name"},
    "last_name": {"ru": "Фамилия", "ky": "Фамилиясы", "en": "Last Name"},
    "email": {"ru": "E-mail:", "ky": "E-mail:", "en": "Email:"},
    "phone_number": {"ru": "Телефон", "ky": "Телефон", "en": "Phone Number"},
    "stay_dates": {"ru": "Даты проживания", "ky": "Болуу күндөрү", "en": "Stay Dates"},
    "check_in_date": {"ru": "Дата заезда", "ky": "Кирүү күнү", "en": "Check-in Date"},
    "check_out_date": {"ru": "Дата выезда", "ky": "Чыгуу күнү", "en": "Check-out Date"},
    "additional_services": {
        "ru": "Дополнительные услуги",
        "ky": "Кошумча кызматтар",
        "en": "Additional Services",
    },
    "confirm_booking": {"ru": "Подтвердить бронь", "ky": "Брондоону ырастоо", "en": "Confirm Booking"},
    "invalid_date_format": {
        "ru": "Неверный формат даты. Используйте ГГГГ-ММ-ДД.",
        "ky": "Датанын форматы туура эмес. ЖЖЖЖ-АА-КК колдонуңуз.",
        "en": "Invalid date format. Use YYYY-MM-DD.",
    },
    "placeholder_first_name": {"ru": "Иван", "ky": "Азамат", "en": "John"},
    "placeholder_last_name": {"ru": "Иванов", "ky": "Токтосунов", "en": "Doe"},
    "placeholder_email": {"ru": "example@mail.com", "ky": "example@mail.com", "en": "john@example.com"},
    "placeholder_phone": {"ru": "+7 700 000 0000", "ky": "+996 700 000 000", "en": "+1 234 567 8900"},
    "booking_confirmed": {
        "ru": "Бронирование подтверждено!",
        "ky": "Брондоо ырасталды!",
        "en": "Booking Confirmed!",
    },
    "booking_thank_you": {
        "ru": "Спасибо за бронирование. Мы будем рады приветствовать вас!",
        "ky": "Брондооңуз үчүн рахмат. Сизди тосуп алууга кубанычтабыз!",
        "en": "Thank you for your reservation. We look forward to welcoming you!",
    },
    "booking_information": {
        "ru": "Информация о бронировании",
        "ky": "Брондоо маалыматы",
        "en": "Booking Information",
    },
    "booking_id": {"ru": "Номер брони:", "ky": "Брондоо номери:", "en": "Booking ID:"},
    "check_in": {"ru": "Заезд:", "ky": "Кирүү:", "en": "Check-in:"},
    "check_out": {"ru": "Выезд:", "ky": "Чыгуу:", "en": "Check-out:"},
    "guest": {"ru": "Гость", "ky": "Конок", "en": "Guest"},
    "name": {"ru": "Имя:", "ky": "Аты-жөнү:", "en": "Name:"},
    "total_price": {"ru": "Итоговая стоимость:", "ky": "Жалпы баа:", "en": "Total Price:"},
    "back_to_rooms": {"ru": "Назад к номерам", "ky": "Бөлмөлөргө кайтуу", "en": "Back to Rooms"},
    "cart_title": {"ru": "Корзина", "ky": "Себет", "en": "Cart"},
    "cart_quantity": {"ru": "Количество", "ky": "Саны", "en": "Quantity"},
    "line_total": {"ru": "Сумма:", "ky": "Жалпы сумма:", "en": "Line total:"},
    "remove_from_cart": {"ru": "Удалить", "ky": "Өчүрүү", "en": "Remove"},
    "cart_summary": {"ru": "Итого", "ky": "Жыйынтык", "en": "Summary"},
    "cart_items_count": {"ru": "Товаров", "ky": "Позициялар", "en": "Items"},
    "go_to_checkout": {"ru": "Перейти к оформлению", "ky": "Жол-жобого өтүү", "en": "Proceed to Checkout"},
    "clear_cart": {"ru": "Очистить корзину", "ky": "Себетти тазалоо", "en": "Clear Cart"},
    "cart_empty_title": {"ru": "Корзина пуста", "ky": "Себет бош", "en": "Cart is Empty"},
    "cart_empty_text": {
        "ru": "Добавьте номера в корзину, чтобы продолжить бронирование.",
        "ky": "Брондоону улантуу үчүн бөлмөлөрдү себетке кошуңуз.",
        "en": "Add rooms to your cart to continue booking.",
    },
    "checkout_title": {"ru": "Оформление", "ky": "Жол-жобо", "en": "Checkout"},
    "checkout_intro": {
        "ru": "Выберите номер, для которого хотите завершить бронирование.",
        "ky": "Брондоону бүтүргүңүз келген бөлмөнү тандаңыз.",
        "en": "Choose a room to complete the booking.",
    },
    "continue_booking": {"ru": "Продолжить бронирование", "ky": "Брондоону улантуу", "en": "Continue Booking"},
    "back_to_cart": {"ru": "Назад в корзину", "ky": "Себетке кайтуу", "en": "Back to Cart"},
    "about_us": {"ru": "О нас", "ky": "Биз жөнүндө", "en": "About Us"},
    "about_hotel_title": {
        "ru": "Об отеле Paradise",
        "ky": "Paradise мейманканасы жөнүндө",
        "en": "About Hotel Paradise",
    },
    "about_intro": {
        "ru": "Отель Paradise расположен в центре города и с 2010 года предлагает гостям сочетание роскоши, комфорта и высокого уровня сервиса.",
        "ky": "Paradise мейманканасы шаардын борборунда жайгашкан жана 2010-жылдан бери люкс, ыңгайлуулук жана жогорку тейлөөнү сунуштап келет.",
        "en": "Nestled in the heart of the city, Hotel Paradise has offered luxury and comfort since 2010.",
    },
    "premium_service": {"ru": "Премиальный сервис", "ky": "Жогорку тейлөө", "en": "Premium Service"},
    "premium_service_text": {
        "ru": "Круглосуточный консьерж и сервис в номер для вашего удобства.",
        "ky": "Сиз үчүн 24/7 консьерж жана бөлмө кызматы жеткиликтүү.",
        "en": "24/7 concierge and room service to make your stay perfect.",
    },
    "prime_location": {"ru": "Удобное расположение", "ky": "Ыңгайлуу жайгашуу", "en": "Prime Location"},
    "prime_location_text": {
        "ru": "Рядом с основными достопримечательностями и бизнес-центрами.",
        "ky": "Негизги кооз жерлерге жана бизнес борборлорго жакын жайгашкан.",
        "en": "Walking distance to major attractions and business centers.",
    },
    "comfort_first": {"ru": "Комфорт прежде всего", "ky": "Комфорт биринчи орунда", "en": "Comfort First"},
    "comfort_first_text": {
        "ru": "Просторные и удобные номера с современными удобствами.",
        "ky": "Заманбап шарттары бар жайлуу жана кенен бөлмөлөр.",
        "en": "Luxurious rooms with premium amenities for ultimate relaxation.",
    },
    "ready_for_luxury": {
        "ru": "Готовы к отдыху в атмосфере комфорта?",
        "ky": "Жайлуу эс алууга даярсызбы?",
        "en": "Ready to experience luxury?",
    },
    "view_our_rooms": {"ru": "Посмотреть номера", "ky": "Бөлмөлөрдү көрүү", "en": "View Our Rooms"},
    "contact_us": {"ru": "Контакты", "ky": "Байланыш", "en": "Contact Us"},
    "get_in_touch": {"ru": "Свяжитесь с нами", "ky": "Биз менен байланышыңыз", "en": "Get in Touch"},
    "contact_intro": {
        "ru": "Есть вопросы? Мы с радостью поможем.",
        "ky": "Суроолоруңуз барбы? Биз жардам берүүгө даярбыз.",
        "en": "Have questions? We'd love to hear from you.",
    },
    "phone": {"ru": "Телефон", "ky": "Телефон", "en": "Phone"},
    "address": {"ru": "Адрес", "ky": "Дарек", "en": "Address"},
    "thank_you": {"ru": "Спасибо!", "ky": "Рахмат!", "en": "Thank you!"},
    "message_sent": {
        "ru": "Ваше сообщение отправлено. Мы скоро свяжемся с вами.",
        "ky": "Билдирүүңүз жөнөтүлдү. Жакында сиз менен байланышабыз.",
        "en": "Your message has been sent. We'll get back to you soon.",
    },
    "send_another_message": {
        "ru": "Отправить еще сообщение",
        "ky": "Дагы билдирүү жөнөтүү",
        "en": "Send Another Message",
    },
    "send_a_message": {"ru": "Отправить сообщение", "ky": "Билдирүү жөнөтүү", "en": "Send a Message"},
    "your_name": {"ru": "Ваше имя", "ky": "Атыңыз", "en": "Your Name"},
    "your_email": {"ru": "Ваш e-mail", "ky": "E-mail'иңиз", "en": "Your Email"},
    "message": {"ru": "Сообщение", "ky": "Билдирүү", "en": "Message"},
    "help_prompt": {
        "ru": "Чем мы можем помочь?",
        "ky": "Кантип жардам бере алабыз?",
        "en": "How can we help you?",
    },
    "send_message": {"ru": "Отправить", "ky": "Жөнөтүү", "en": "Send Message"},
    "placeholder_full_name": {"ru": "Иван Иванов", "ky": "Азамат Токтосунов", "en": "John Doe"},
    "address_line_1": {"ru": "ул. Paradise, 123", "ky": "Paradise көчөсү, 123", "en": "123 Paradise Street"},
    "address_line_2": {"ru": "Нью-Йорк, NY 10001", "ky": "Нью-Йорк, NY 10001", "en": "New York, NY 10001"},
}


def _resolve_language(context):
    request = context.get("request")
    if request is not None:
        language = getattr(request, "LANGUAGE_CODE", None)
        if language:
            return language.split("-")[0]
        session_language = request.session.get("django_language")
        if session_language:
            return session_language.split("-")[0]
    return "ru"


@register.simple_tag(takes_context=True)
def tr(context, key, **kwargs):
    translation_item = TRANSLATIONS.get(key)
    if translation_item is None:
        return key

    language = _resolve_language(context)
    text = translation_item.get(language) or translation_item.get("ru")

    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, ValueError):
            return text
    return text
