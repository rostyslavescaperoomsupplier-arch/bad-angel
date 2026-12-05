# -*- coding: utf-8 -*-
"""Tlumaczenia strony Salon Urody BAD ANGEL: PL / UK / RU / EN."""

LANGS = ["pl", "uk", "ru", "en"]
LANG_LABEL = {"pl": "PL", "uk": "UA", "ru": "RU", "en": "EN"}

# klucze z tekstem zawierajacym HTML (<br>) -> podmieniane przez innerHTML
HTML_KEYS = {"contact_addr_value", "contact_hours_value"}

# ---- interfejs / sekcje ----
UI = {
 "nav_services": {"pl":"Usługi","uk":"Послуги","ru":"Услуги","en":"Services"},
 "nav_team":     {"pl":"Zespół","uk":"Команда","ru":"Команда","en":"Team"},
 "nav_reviews":  {"pl":"Opinie","uk":"Відгуки","ru":"Отзывы","en":"Reviews"},
 "nav_contact":  {"pl":"Kontakt","uk":"Контакти","ru":"Контакты","en":"Contact"},
 "rel_title":    {"pl":"Zobacz też","uk":"Дивіться також","ru":"Смотрите также","en":"See also"},
 "btn_book":     {"pl":"Rezerwuj","uk":"Записатися","ru":"Записаться","en":"Book now"},
 "book_online":  {"pl":"Zapisz się przez Instagram →","uk":"Запис через Instagram →","ru":"Запись через Instagram →","en":"Book via Instagram →"},
 "hero_eyebrow": {"pl":"Salon Urody · Szczecin","uk":"Салон краси · Щецін","ru":"Салон красоты · Щецин","en":"Beauty Salon · Szczecin"},
 # --- SEO: tytuly i opisy stron (jezyk glowny = polski, reszta ma wlasne URL-e) ---
 "seo_home_title":{"pl":"Salon Urody BAD ANGEL Szczecin — manicure, pedicure, rzęsy, brwi, masaż",
   "uk":"Салон краси BAD ANGEL Щецін — манікюр, педикюр, вії, брови, масаж",
   "ru":"Салон красоты BAD ANGEL Щецин — маникюр, педикюр, ресницы, брови, массаж",
   "en":"BAD ANGEL Beauty Salon Szczecin — manicure, pedicure, lashes, brows, massage"},
 "seo_home_desc":{"pl":"Salon Urody BAD ANGEL w Szczecinie, aleja Wyzwolenia 5/10. Manicure, pedicure, przedłużanie rzęs, brwi, masaż, mikroneedling. Ocena {RATING} — {n} opinii. Rezerwacja online.",
   "uk":"Салон краси BAD ANGEL у Щеціні, aleja Wyzwolenia 5/10. Манікюр, педикюр, нарощування вій, брови, масаж, мікронідлінг. Оцінка {RATING} — {n} відгуків. Запис онлайн.",
   "ru":"Салон красоты BAD ANGEL в Щецине, aleja Wyzwolenia 5/10. Маникюр, педикюр, наращивание ресниц, брови, массаж, микронидлинг. Оценка {RATING} — {n} отзывов. Запись онлайн.",
   "en":"BAD ANGEL beauty salon in Szczecin, aleja Wyzwolenia 5/10. Manicure, pedicure, lash extensions, brows, massage, microneedling. Rated {RATING} from {n} reviews. Book online."},
 "seo_portfolio_title":{"pl":"Portfolio — Salon Urody BAD ANGEL Szczecin","uk":"Портфоліо — салон краси BAD ANGEL Щецін",
   "ru":"Портфолио — салон красоты BAD ANGEL Щецин","en":"Portfolio — BAD ANGEL Beauty Salon Szczecin"},
 "seo_portfolio_desc":{"pl":"Portfolio prac Salon Urody BAD ANGEL w Szczecinie — manicure, pedicure, rzęsy, brwi.",
   "uk":"Портфоліо робіт салону краси BAD ANGEL у Щеціні — манікюр, педикюр, вії, брови.",
   "ru":"Портфолио работ салона красоты BAD ANGEL в Щецине — маникюр, педикюр, ресницы, брови.",
   "en":"Work portfolio of BAD ANGEL beauty salon in Szczecin — manicure, pedicure, lashes, brows."},
 "seo_calc_title":{"pl":"Kalkulator cen — Salon Urody BAD ANGEL","uk":"Калькулятор цін — салон краси BAD ANGEL",
   "ru":"Калькулятор цен — салон красоты BAD ANGEL","en":"Price calculator — BAD ANGEL Beauty Salon"},
 "seo_calc_desc":{"pl":"Kalkulator orientacyjnych cen usług Salon Urody BAD ANGEL w Szczecinie.",
   "uk":"Калькулятор орієнтовних цін послуг салону краси BAD ANGEL у Щеціні.",
   "ru":"Калькулятор ориентировочных цен услуг салона красоты BAD ANGEL в Щецине.",
   "en":"Estimated price calculator for BAD ANGEL beauty salon services in Szczecin."},
 "seo_in_szczecin":{"pl":"w Szczecinie","uk":"у Щеціні","ru":"в Щецине","en":"in Szczecin"},
 "seo_booksy":{"pl":"Zapisy przez wiadomość na Instagramie.","uk":"Запис через повідомлення в Instagram.",
   "ru":"Запись через сообщение в Instagram.","en":"Book with a message on Instagram."},
 # --- wyszukiwarka cennika ---
 "search_label":{"pl":"Szukaj usługi","uk":"Пошук послуги","ru":"Поиск услуги","en":"Search services"},
 "search_ph":{"pl":"Szukaj: manicure, rzęsy, masaż…","uk":"Пошук: манікюр, вії, масаж…",
   "ru":"Поиск: маникюр, ресницы, массаж…","en":"Search: manicure, lashes, massage…"},
 "search_hint":{"pl":"Nazwy usług są po polsku, tak jak w cenniku. Kategorię znajdziesz w swoim języku.",
   "uk":"Назви послуг польською — як у прайсі. Категорію знайдете своєю мовою.",
   "ru":"Названия услуг на польском — как в прайсе. Категорию найдёте на своём языке.",
   "en":"Service names are in Polish, as in the price list. Categories match your language."},
 "search_none":{"pl":"Brak wyników","uk":"Нічого не знайдено","ru":"Ничего не найдено","en":"No results"},
 "ba_handle_label":{"pl":"Przesuń, aby porównać","uk":"Перетягніть, щоб порівняти",
   "ru":"Потяните, чтобы сравнить","en":"Drag to compare"},
 "ba_cap_brwi":{"pl":"Laminacja brwi","uk":"Ламінування брів","ru":"Ламинирование бровей","en":"Brow lamination"},
 "ba_cap_blizny":{"pl":"Mikroneedling","uk":"Мікронідлінг","ru":"Микронидлинг","en":"Microneedling"},
 "hero_cue": {"pl":"Usługi","uk":"Послуги","ru":"Услуги","en":"Services"},
 "hero_rating":  {"pl":"{RATING} · {REVIEWS} opinii","uk":"{RATING} · {REVIEWS} відгуків","ru":"{RATING} · {REVIEWS} отзывов","en":"{RATING} · {REVIEWS} reviews"},
 "btn_book_visit":{"pl":"Zarezerwuj wizytę","uk":"Записатися на візит","ru":"Записаться на визит","en":"Book a visit"},
 "btn_see_services":{"pl":"Zobacz usługi","uk":"Переглянути послуги","ru":"Смотреть услуги","en":"See services"},
 "sec_services_title":{"pl":"Usługi","uk":"Послуги","ru":"Услуги","en":"Services"},
 "sec_services_sub":{"pl":"Pełen zakres pielęgnacji — dłonie, stopy, spojrzenie i ciało.",
   "uk":"Повний спектр догляду — руки, стопи, погляд і тіло.",
   "ru":"Полный спектр ухода — руки, стопы, взгляд и тело.",
   "en":"A full range of care — hands, feet, gaze and body."},
 "feat1_title":{"pl":"Paznokcie, które robią wrażenie","uk":"Нігті, що вражають","ru":"Ногти, которые впечатляют","en":"Nails that impress"},
 "feat1_text":{"pl":"Manicure higieniczny, hybrydowy i japoński, odnowa żelowa oraz przedłużanie paznokci w każdej długości. Precyzja, trwałość i wykończenie dopracowane w każdym detalu.",
   "uk":"Гігієнічний, гібридний і японський манікюр, корекція гелю та нарощування нігтів будь-якої довжини. Точність, стійкість і бездоганне оздоблення в кожній деталі.",
   "ru":"Гигиенический, гибридный и японский маникюр, коррекция геля и наращивание ногтей любой длины. Точность, стойкость и безупречное покрытие в каждой детали.",
   "en":"Hygienic, gel and Japanese manicure, gel refills and nail extensions in any length. Precision, durability and a finish perfected in every detail."},
 "feat2_eyebrow":{"pl":"Spojrzenie","uk":"Погляд","ru":"Взгляд","en":"The gaze"},
 "feat2_title":{"pl":"Rzęsy i brwi bez kompromisów","uk":"Вії та брови без компромісів","ru":"Ресницы и брови без компромиссов","en":"Lashes and brows, no compromise"},
 "feat2_text":{"pl":"Przedłużanie rzęs od 1:1 do 1:6, laminacja z botoksem oraz koloryzacja i regulacja brwi. Naturalny efekt, który podkreśla urodę oczu.",
   "uk":"Нарощування вій від 1:1 до 1:6, ламінування з ботоксом, фарбування та корекція брів. Натуральний ефект, що підкреслює красу очей.",
   "ru":"Наращивание ресниц от 1:1 до 1:6, ламинирование с ботоксом, окрашивание и коррекция бровей. Натуральный эффект, подчёркивающий красоту глаз.",
   "en":"Lash extensions from 1:1 to 1:6, lamination with botox, plus brow tinting and shaping. A natural effect that highlights the beauty of the eyes."},
 "sec_team_title":{"pl":"Nasz zespół","uk":"Наша команда","ru":"Наша команда","en":"Our team"},
 "sec_team_sub":{"pl":"Specjalistki z pasją i indywidualnym podejściem do każdej wizyty.",
   "uk":"Майстрині з пристрастю та індивідуальним підходом до кожного візиту.",
   "ru":"Мастера с увлечённостью и индивидуальным подходом к каждому визиту.",
   "en":"Specialists with passion and an individual approach to every visit."},
 "sec_reviews_title":{"pl":"Opinie klientów","uk":"Відгуки клієнтів","ru":"Отзывы клиентов","en":"Client reviews"},
 "sec_reviews_sub":{"pl":"{RATING} na podstawie {REVIEWS} opinii","uk":"{RATING} на основі {REVIEWS} відгуків",
   "ru":"{RATING} на основе {REVIEWS} отзывов","en":"{RATING} based on {REVIEWS} reviews"},
 "all_reviews":{"pl":"Wszystkie opinie","uk":"Всі відгуки","ru":"Все отзывы","en":"All reviews"},
 "sec_contact_title":{"pl":"Odwiedź nas","uk":"Завітайте до нас","ru":"Посетите нас","en":"Visit us"},
 "sec_contact_sub":{"pl":"Zapraszamy do serca Szczecina.","uk":"Запрошуємо в серце Щеціна.","ru":"Приглашаем в сердце Щецина.","en":"Welcome to the heart of Szczecin."},
 "contact_addr_label":{"pl":"Adres","uk":"Адреса","ru":"Адрес","en":"Address"},
 "contact_addr_value":{"pl":"aleja Wyzwolenia 5/10<br>Wejście od ul. Małopolskiej<br>70-552 Szczecin",
   "uk":"алея Визволення 5/10<br>Вхід з вул. Малопольської<br>70-552 Щецін",
   "ru":"аллея Вызволения 5/10<br>Вход с ул. Малопольской<br>70-552 Щецин",
   "en":"aleja Wyzwolenia 5/10<br>Entrance from Małopolska St.<br>70-552 Szczecin"},
 "contact_hours_label":{"pl":"Godziny otwarcia","uk":"Години роботи","ru":"Часы работы","en":"Opening hours"},
 "contact_hours_value":{"pl":"Poniedziałek – Niedziela<br>09:00 – 20:00","uk":"Понеділок – Неділя<br>09:00 – 20:00",
   "ru":"Понедельник – Воскресенье<br>09:00 – 20:00","en":"Monday – Sunday<br>09:00 – 20:00"},
 "contact_amen_label":{"pl":"Udogodnienia","uk":"Зручності","ru":"Удобства","en":"Amenities"},
 "contact_amen_value":{"pl":"Parking · Wi-Fi · Płatność kartą · Program lojalnościowy · Przyjazne dzieciom",
   "uk":"Парковка · Wi-Fi · Оплата карткою · Програма лояльності · Дружньо до дітей",
   "ru":"Парковка · Wi-Fi · Оплата картой · Программа лояльности · Можно с детьми",
   "en":"Parking · Wi-Fi · Card payment · Loyalty program · Kid-friendly"},
 "contact_book":{"pl":"Napisz na Instagramie","uk":"Написати в Instagram","ru":"Написать в Instagram","en":"Message us on Instagram"},
 "card_cta":{"pl":"Zobacz i rezerwuj →","uk":"Переглянути і записатися →","ru":"Посмотреть и записаться →","en":"View & book →"},
 "unit_uslug":{"pl":"usług","uk":"послуг","ru":"услуг","en":"services"},
 "crumb_home":{"pl":"Strona główna","uk":"Головна","ru":"Главная","en":"Home"},
 "svc_book_visit":{"pl":"Zarezerwuj wizytę","uk":"Записатися на візит","ru":"Записаться на визит","en":"Book a visit"},
 "svc_other":{"pl":"Inne usługi","uk":"Інші послуги","ru":"Другие услуги","en":"Other services"},
 "gallery_title":{"pl":"Nasze prace","uk":"Наші роботи","ru":"Наши работы","en":"Our work"},
 "gallery_photos":{"pl":"zdjęć z naszego salonu","uk":"фото з нашого салону","ru":"фото из нашего салона","en":"photos from our salon"},
 "master_services_by":{"pl":"Usługi u","uk":"Послуги у","ru":"Услуги у","en":"Services by"},
 "master_works_by":{"pl":"Prace","uk":"Роботи","ru":"Работы","en":"Work by"},
 "master_all_team":{"pl":"Cały zespół","uk":"Вся команда","ru":"Вся команда","en":"Whole team"},
 # --- funkcje ---
 "open_now":{"pl":"Otwarte teraz","uk":"Зараз відкрито","ru":"Открыто сейчас","en":"Open now"},
 "closed_now":{"pl":"Teraz zamknięte","uk":"Зараз зачинено","ru":"Сейчас закрыто","en":"Closed now"},
 "gift_title":{"pl":"Karty podarunkowe","uk":"Подарункові картки","ru":"Подарочные карты","en":"Gift cards"},
 "gift_text":{"pl":"Szukasz idealnego prezentu? Podaruj bliskim voucher do naszego salonu.",
   "uk":"Шукаєте ідеальний подарунок? Подаруйте близьким сертифікат у наш салон.",
   "ru":"Ищете идеальный подарок? Подарите близким сертификат в наш салон.",
   "en":"Looking for the perfect gift? Give your loved ones a voucher to our salon."},
 "gift_btn":{"pl":"Zobacz karty","uk":"Переглянути картки","ru":"Смотреть карты","en":"View cards"},
 "faq_title":{"pl":"Częste pytania","uk":"Часті питання","ru":"Частые вопросы","en":"FAQ"},
 "faq_q0":{"pl":"Jak umówić wizytę?","uk":"Як записатися на візит?","ru":"Как записаться на визит?","en":"How do I book a visit?"},
 "faq_a0":{"pl":"Napisz do nas na Instagramie — kliknij „Rezerwuj”, podaj usługę i dogodny termin, a odpiszemy z wolnymi godzinami.",
   "uk":"Напишіть нам в Instagram — натисніть «Записатися», вкажіть послугу та зручний час, і ми відповімо з вільними годинами.",
   "ru":"Напишите нам в Instagram — нажмите «Записаться», укажите услугу и удобное время, и мы ответим со свободными часами.",
   "en":"Message us on Instagram — click “Book”, tell us the service and a time that suits you, and we will reply with free slots."},
 "faq_q1":{"pl":"Czy muszę umawiać się wcześniej?","uk":"Чи потрібен попередній запис?","ru":"Нужна ли предварительная запись?","en":"Do I need to book in advance?"},
 "faq_a1":{"pl":"Tak, pracujemy wyłącznie po wcześniejszej rezerwacji. Nowych klientów obowiązuje konsultacja.",
   "uk":"Так, ми працюємо лише за попереднім записом. Для нових клієнтів обов'язкова консультація.",
   "ru":"Да, мы работаем только по предварительной записи. Для новых клиентов обязательна консультация.",
   "en":"Yes, we work by appointment only. New clients require a consultation."},
 "faq_q2":{"pl":"Jak mogę zapłacić?","uk":"Як можна оплатити?","ru":"Как можно оплатить?","en":"How can I pay?"},
 "faq_a2":{"pl":"Akceptujemy płatność kartą i gotówką. Prowadzimy też program lojalnościowy dla stałych klientów.",
   "uk":"Приймаємо оплату карткою та готівкою. Також маємо програму лояльності для постійних клієнтів.",
   "ru":"Принимаем оплату картой и наличными. Также есть программа лояльности для постоянных клиентов.",
   "en":"We accept card and cash payments. We also run a loyalty program for regular clients."},
 "faq_q3":{"pl":"Gdzie się znajdujecie?","uk":"Де ви знаходитесь?","ru":"Где вы находитесь?","en":"Where are you located?"},
 "faq_a3":{"pl":"aleja Wyzwolenia 5/10 w Szczecinie, wejście od ul. Małopolskiej. Dostępny parking i Wi-Fi.",
   "uk":"алея Визволення 5/10 у Щеціні, вхід з вул. Малопольської. Є парковка та Wi-Fi.",
   "ru":"аллея Вызволения 5/10 в Щецине, вход с ул. Малопольской. Есть парковка и Wi-Fi.",
   "en":"aleja Wyzwolenia 5/10 in Szczecin, entrance from Małopolska St. Parking and Wi-Fi available."},
 # --- kalkulator ---
 "nav_calc":{"pl":"Kalkulator","uk":"Калькулятор","ru":"Калькулятор","en":"Calculator"},
 "calc_title":{"pl":"Kalkulator cen","uk":"Калькулятор цін","ru":"Калькулятор цен","en":"Price calculator"},
 "calc_sub":{"pl":"Zaznacz usługi i zobacz orientacyjny koszt wizyty.",
   "uk":"Позначте послуги та побачте орієнтовну вартість візиту.",
   "ru":"Отметьте услуги и посмотрите ориентировочную стоимость визита.",
   "en":"Select services and see the estimated cost of your visit."},
 "calc_total":{"pl":"Razem","uk":"Разом","ru":"Итого","en":"Total"},
 "calc_count":{"pl":"wybrano","uk":"обрано","ru":"выбрано","en":"selected"},
 "calc_empty":{"pl":"Zaznacz usługi, aby zobaczyć sumę.","uk":"Позначте послуги, щоб побачити суму.",
   "ru":"Отметьте услуги, чтобы увидеть сумму.","en":"Select services to see the total."},
 "calc_note":{"pl":"Ceny orientacyjne. Znak „od” oznacza cenę początkową. Ostateczny koszt ustala specjalistka.",
   "uk":"Ціни орієнтовні. Знак «від» означає початкову ціну. Остаточну вартість визначає майстриня.",
   "ru":"Цены ориентировочные. Знак «от» означает начальную цену. Итоговую стоимость определяет мастер.",
   "en":"Prices are approximate. “from” marks a starting price. The final cost is set by the specialist."},
 "calc_clear":{"pl":"Wyczyść","uk":"Очистити","ru":"Очистить","en":"Clear"},
 # --- udostepnianie ---
 "share_title":{"pl":"Poleć nas znajomym","uk":"Порадь нас друзям","ru":"Порекомендуй нас друзьям","en":"Share with friends"},
 "share_sub":{"pl":"Podziel się salonem BAD ANGEL — jednym kliknięciem.",
   "uk":"Поділіться салоном BAD ANGEL — одним кліком.",
   "ru":"Поделитесь салоном BAD ANGEL — одним кликом.",
   "en":"Share BAD ANGEL salon — in one click."},
 "share_copy":{"pl":"Kopiuj link","uk":"Копіювати посилання","ru":"Копировать ссылку","en":"Copy link"},
 "share_copied":{"pl":"Skopiowano!","uk":"Скопійовано!","ru":"Скопировано!","en":"Copied!"},
 # --- portfolio ---
 "nav_portfolio":{"pl":"Portfolio","uk":"Портфоліо","ru":"Портфолио","en":"Portfolio"},
 "portfolio_title":{"pl":"Portfolio","uk":"Портфоліо","ru":"Портфолио","en":"Portfolio"},
 "portfolio_sub":{"pl":"Nasze prace — wybierz kategorię.","uk":"Наші роботи — оберіть категорію.",
   "ru":"Наши работы — выберите категорию.","en":"Our work — pick a category."},
 "filter_all":{"pl":"Wszystko","uk":"Все","ru":"Все","en":"All"},
 # --- przed / po ---
 "ba_title":{"pl":"Efekty: przed i po","uk":"Ефекти: до і після","ru":"Эффект: до и после","en":"Results: before & after"},
 "ba_sub":{"pl":"Prawdziwe zdjęcia naszych klientek. Przeciągnij suwak, aby zobaczyć różnicę.",
   "uk":"Справжні фото наших клієнток. Перетягніть повзунок, щоб побачити різницю.",
   "ru":"Настоящие фото наших клиенток. Потяните ползунок, чтобы увидеть разницу.",
   "en":"Real photos of our clients. Drag the slider to see the difference."},
 "ba_before":{"pl":"PRZED","uk":"ДО","ru":"ДО","en":"BEFORE"},
 "ba_after":{"pl":"PO","uk":"ПІСЛЯ","ru":"ПОСЛЕ","en":"AFTER"},
}

# ---- kategorie ----
CAT = {
 "manicure":{
   "name":{"pl":"Manicure","uk":"Манікюр","ru":"Маникюр","en":"Manicure"},
   "tag":{"pl":"Dłonie","uk":"Руки","ru":"Руки","en":"Hands"},
   "lead":{"pl":"Precyzyjne dłonie na każdą okazję","uk":"Доглянуті руки на будь-яку нагоду","ru":"Ухоженные руки на любой случай","en":"Flawless hands for any occasion"},
   "intro":{"pl":"Manicure higieniczny, hybrydowy i japoński, odnowa żelowa oraz przedłużanie paznokci w każdej długości. Dbałość o skórki, trwałość koloru i wykończenie dopracowane w detalu.",
     "uk":"Гігієнічний, гібридний і японський манікюр, корекція гелю та нарощування нігтів будь-якої довжини. Увага до кутикули, стійкість кольору й ретельне завершення.",
     "ru":"Гигиенический, гибридный и японский маникюр, коррекция геля и наращивание ногтей любой длины. Внимание к кутикуле, стойкость цвета и тщательная отделка.",
     "en":"Hygienic, gel and Japanese manicure, gel refills and nail extensions in any length. Careful cuticle work, lasting colour and a detailed finish."}},
 "pedicure":{
   "name":{"pl":"Pedicure","uk":"Педикюр","ru":"Педикюр","en":"Pedicure"},
   "tag":{"pl":"Stopy","uk":"Стопи","ru":"Стопы","en":"Feet"},
   "lead":{"pl":"Zadbane stopy od pierwszego kroku","uk":"Доглянуті стопи з першого кроку","ru":"Ухоженные стопы с первого шага","en":"Cared-for feet from the first step"},
   "intro":{"pl":"Opracowanie stóp i paznokci w komfortowej atmosferze. Od klasyki po pełny zabieg hybrydowy z pielęgnacją pięt.",
     "uk":"Обробка стоп і нігтів у комфортній атмосфері. Від класики до повного гібридного догляду з опрацюванням п'ят.",
     "ru":"Обработка стоп и ногтей в комфортной атмосфере. От классики до полного гибридного ухода с обработкой пяток.",
     "en":"Foot and nail care in a relaxing atmosphere. From classic to a full hybrid treatment with heel care."}},
 "rzesy":{
   "name":{"pl":"Przedłużanie rzęs","uk":"Нарощування вій","ru":"Наращивание ресниц","en":"Lash extensions"},
   "tag":{"pl":"Spojrzenie","uk":"Погляд","ru":"Взгляд","en":"The gaze"},
   "lead":{"pl":"Spojrzenie, które przyciąga uwagę","uk":"Погляд, що привертає увагу","ru":"Взгляд, который притягивает","en":"A gaze that draws attention"},
   "intro":{"pl":"Przedłużanie rzęs w objętościach od 1:1 do 1:6. Naturalny lub wyrazisty efekt dobrany do kształtu oka.",
     "uk":"Нарощування вій в об'ємах від 1:1 до 1:6. Натуральний або виразний ефект під форму ока.",
     "ru":"Наращивание ресниц в объёмах от 1:1 до 1:6. Натуральный или выразительный эффект под форму глаза.",
     "en":"Lash extensions in volumes from 1:1 to 1:6. A natural or bold effect matched to the shape of your eye."}},
 "brwi":{
   "name":{"pl":"Brwi i rzęsy","uk":"Брови та вії","ru":"Брови и ресницы","en":"Brows & lashes"},
   "tag":{"pl":"Brwi & Laminacja","uk":"Брови та ламінування","ru":"Брови и ламинирование","en":"Brows & lamination"},
   "lead":{"pl":"Naturalna oprawa oka","uk":"Природне обрамлення ока","ru":"Естественное обрамление глаз","en":"A natural frame for the eyes"},
   "intro":{"pl":"Regulacja i koloryzacja brwi i rzęs oraz laminacja z botoksem. Podkreślamy urodę, dbając o kondycję włosków.",
     "uk":"Корекція та фарбування брів і вій, ламінування з ботоксом. Підкреслюємо красу, дбаючи про стан волосків.",
     "ru":"Коррекция и окрашивание бровей и ресниц, ламинирование с ботоксом. Подчёркиваем красоту, заботясь о состоянии волосков.",
     "en":"Brow and lash shaping and tinting, plus lamination with botox. We enhance your look while caring for the hairs."}},
 "masaz":{
   "name":{"pl":"Masaż","uk":"Масаж","ru":"Массаж","en":"Massage"},
   "tag":{"pl":"Ciało & Relaks","uk":"Тіло та релакс","ru":"Тело и релакс","en":"Body & relax"},
   "lead":{"pl":"Chwila wytchnienia dla ciała","uk":"Мить відпочинку для тіла","ru":"Минута отдыха для тела","en":"A moment of respite for the body"},
   "intro":{"pl":"Masaże relaksacyjne całego ciała, pleców, karku, nóg, stóp i dłoni. Od pół godziny do półtorej, dopasowane do Twoich potrzeb.",
     "uk":"Розслаблюючий масаж усього тіла, спини, шиї, ніг, стоп і рук. Від пів години до півтори, під ваші потреби.",
     "ru":"Расслабляющий массаж всего тела, спины, шеи, ног, стоп и рук. От получаса до полутора, под ваши потребности.",
     "en":"Relaxing massage for the whole body, back, neck, legs, feet and hands. From half an hour to ninety minutes, tailored to you."}},
 "spa":{
   "name":{"pl":"SPA dłoni i stóp","uk":"SPA для рук і стоп","ru":"SPA для рук и стоп","en":"Hand & foot SPA"},
   "tag":{"pl":"Pielęgnacja","uk":"Догляд","ru":"Уход","en":"Care"},
   "lead":{"pl":"Regeneracja dla zmęczonych dłoni i stóp","uk":"Відновлення для втомлених рук і стоп","ru":"Восстановление для уставших рук и стоп","en":"Renewal for tired hands and feet"},
   "intro":{"pl":"Półgodzinny rytuał SPA nawilża i wygładza skórę dłoni lub stóp. Dobrze łączy się z manicure albo pedicure podczas jednej wizyty.",
     "uk":"Півгодинний SPA-ритуал зволожує та розгладжує шкіру рук або стоп. Добре поєднується з манікюром чи педикюром за один візит.",
     "ru":"Получасовой SPA-ритуал увлажняет и разглаживает кожу рук или стоп. Хорошо сочетается с маникюром или педикюром за один визит.",
     "en":"A half-hour SPA ritual that moisturises and smooths the skin of the hands or feet. Pairs well with a manicure or pedicure in one visit."}},
 "blizny":{
   "name":{"pl":"Blizny i rozstępy","uk":"Шрами та розтяжки","ru":"Шрамы и растяжки","en":"Scars & stretch marks"},
   "tag":{"pl":"Zabiegi specjalne","uk":"Спеціальні процедури","ru":"Специальные процедуры","en":"Special treatments"},
   "lead":{"pl":"Skóra gładsza po zabiegu","uk":"Гладша шкіра після процедури","ru":"Более гладкая кожа после процедуры","en":"Smoother skin after treatment"},
   "intro":{"pl":"Profesjonalna redukcja blizn i rozstępów. Zauważalny efekt już po pierwszym zabiegu, dobierany indywidualnie.",
     "uk":"Професійна редукція шрамів і розтяжок. Помітний ефект вже після першої процедури, підбирається індивідуально.",
     "ru":"Профессиональная редукция шрамов и растяжек. Заметный эффект уже после первой процедуры, подбирается индивидуально.",
     "en":"Professional scar and stretch-mark reduction. Visible results after the first session, tailored individually."}},
 "makijaz":{
   "name":{"pl":"Makijaż i włosy","uk":"Макіяж і волосся","ru":"Макияж и волосы","en":"Make-up & hair"},
   "tag":{"pl":"Stylizacja","uk":"Стилізація","ru":"Стилизация","en":"Styling"},
   "lead":{"pl":"Gotowa na swoje wydarzenie","uk":"Готова до своєї події","ru":"Готова к своему событию","en":"Ready for your occasion"},
   "intro":{"pl":"Makijaż dzienny, okolicznościowy i ślubny, loki i fale oraz przedłużanie włosów naturalnych i bio proteinowych.",
     "uk":"Денний, святковий і весільний макіяж, локони та хвилі, а також нарощування натурального та біопротеїнового волосся.",
     "ru":"Дневной, вечерний и свадебный макияж, локоны и волны, а также наращивание натуральных и биопротеиновых волос.",
     "en":"Day, occasion and bridal make-up, curls and waves, plus natural and bio-protein hair extensions."}}
}

# ---- mastrzy: role + bio ----
MASTER = {
 "wiktoria":{
   "role":{"pl":"Mikroneedling i blizny","uk":"Мікронідлінг і шрами","ru":"Микронидлинг и шрамы","en":"Microneedling & scars"},
   "bio":[
     {"pl":"Specjalistka mikroneedlingu po szkoleniach w Akademii LIBRO w Warszawie. Skupia się na terapii regeneracyjnej blizn, rozstępów, śladów po trądziku i przebarwień oraz poprawie jakości i gęstości skóry.",
      "uk":"Спеціалістка з мікронідлінгу після навчання в Академії LIBRO у Варшаві. Зосереджена на регенеративній терапії шрамів, розтяжок, слідів від акне та пігментації, а також на покращенні якості й щільності шкіри.",
      "ru":"Специалист по микронидлингу после обучения в Академии LIBRO в Варшаве. Сосредоточена на регенеративной терапии шрамов, растяжек, следов от акне и пигментации, а также на улучшении качества и плотности кожи.",
      "en":"A microneedling specialist trained at the LIBRO Academy in Warsaw. She focuses on regenerative therapy of scars, stretch marks, post-acne marks and pigmentation, and on improving skin quality and density."},
     {"pl":"Posiada międzynarodową akredytację KCCK z wyróżnieniem oraz certyfikat Global Creative Masters. Stale podnosi kwalifikacje — m.in. egzosomy i polinukleotydy w mikroneedlingu.",
      "uk":"Має міжнародну акредитацію KCCK з відзнакою та сертифікат Global Creative Masters. Постійно підвищує кваліфікацію — зокрема екзосоми та полінуклеотиди в мікронідлінгу.",
      "ru":"Имеет международную аккредитацию KCCK с отличием и сертификат Global Creative Masters. Постоянно повышает квалификацию — в том числе экзосомы и полинуклеотиды в микронидлинге.",
      "en":"She holds an international KCCK accreditation with honours and a Global Creative Masters certificate. She continually develops her skills — including exosomes and polynucleotides in microneedling."},
     {"pl":"Każdy etap zabiegu dokładnie wyjaśnia, a efekty jej pracy widoczne są już po pierwszej wizycie.",
      "uk":"Кожен етап процедури детально пояснює, а результати її роботи помітні вже після першого візиту.",
      "ru":"Каждый этап процедуры подробно объясняет, а результаты её работы заметны уже после первого визита.",
      "en":"She explains every step of the treatment in detail, and the results of her work are visible after the very first visit."}]},
 "emilia":{
   "role":{"pl":"Stylizacja paznokci, brwi i rzęs","uk":"Стилізація нігтів, брів та вій","ru":"Стилизация ногтей, бровей и ресниц","en":"Nail, brow & lash styling"},
   "bio":[
     {"pl":"Stylistka paznokci, brwi i rzęs z ponad 16-letnim doświadczeniem w branży beauty — od 2009 roku pracowała w jednym ze szczecińskich salonów kosmetycznych. Jest też absolwentką Państwowego Liceum Sztuk Plastycznych, co widać w precyzji i wyczuciu koloru w jej stylizacjach.",
      "uk":"Майстриня нігтів, брів і вій з понад 16-річним досвідом у beauty-індустрії — від 2009 року працювала в одному зі щецинських косметичних салонів. Вона також випускниця Державного ліцею образотворчих мистецтв, і це видно в точності та відчутті кольору в її роботах.",
      "ru":"Мастер по ногтям, бровям и ресницам с более чем 16-летним опытом в бьюти-индустрии — с 2009 года работала в одном из щецинских косметических салонов. Она также выпускница Государственного лицея изобразительных искусств, и это видно в точности и чувстве цвета в её работах.",
      "en":"A nail, brow and lash stylist with over 16 years in the beauty industry — since 2009 she worked at one of Szczecin's beauty salons. She is also a graduate of the State School of Fine Arts, which shows in the precision and colour sense of her work."},
     {"pl":"Wykonuje manicure i pedicure hybrydowy oraz klasyczny (damski i męski), żelowanie na formie i odnowę żelu. Zdobi paznokcie techniką french, ombre i „kocie oko”, maluje też wzory na życzenie. Skórki opracowuje bezpiecznie i bezboleśnie.",
      "uk":"Виконує гібридний і класичний манікюр та педикюр (жіночий і чоловічий), нарощування гелем на формі та корекцію гелю. Прикрашає нігті технікою френч, омбре та «котяче око», малює візерунки на замовлення. Кутикулу опрацьовує безпечно й безболісно.",
      "ru":"Выполняет гибридный и классический маникюр и педикюр (женский и мужской), наращивание гелем на форме и коррекцию геля. Украшает ногти техникой френч, омбре и «кошачий глаз», рисует узоры на заказ. Кутикулу обрабатывает безопасно и безболезненно.",
      "en":"She does gel and classic manicure and pedicure (for women and men), gel extensions on forms and gel refills. She decorates nails with French, ombré and cat-eye effects, and paints custom designs. Cuticles are worked on safely and painlessly."},
     {"pl":"Zajmuje się również regulacją brwi i koloryzacją henną oraz przedłużaniem i zagęszczaniem rzęs. Dba o sterylność narzędzi i chętnie doradzi, jak zadbać o paznokcie między wizytami.",
      "uk":"Також займається корекцією брів і фарбуванням хною та нарощуванням і згущенням вій. Дбає про стерильність інструментів і охоче підкаже, як доглядати за нігтями між візитами.",
      "ru":"Также занимается коррекцией бровей и окрашиванием хной, наращиванием и уплотнением ресниц. Следит за стерильностью инструментов и охотно подскажет, как ухаживать за ногтями между визитами.",
      "en":"She also shapes brows and tints them with henna, and does lash extensions and volume infills. She keeps her tools sterile and is happy to advise on caring for your nails between visits."}]},
 "natasha":{
   "role":{"pl":"Paznokcie, brwi i rzęsy","uk":"Нігті, брови та вії","ru":"Ногти, брови и ресницы","en":"Nails, brows & lashes"},
   "bio":[]},
 "elena":{
   "role":{"pl":"Rzęsy i brwi","uk":"Вії та брови","ru":"Ресницы и брови","en":"Lashes & brows"},
   "bio":[]},
 "ola":{
   "role":{"pl":"Paznokcie, rzęsy i brwi","uk":"Нігті, вії та брови","ru":"Ногти, ресницы и брови","en":"Nails, lashes & brows"},
   "bio":[
     {"pl":"Aleksandra, dla klientek Ola. Z wykształcenia technik usług kosmetycznych, stylizacją paznokci zajmuje się od 2007 roku i ma za sobą liczne szkolenia z branży beauty.",
      "uk":"Александра, для клієнток просто Оля. За освітою технік косметичних послуг, стилізацією нігтів займається з 2007 року і пройшла чимало навчань у beauty-сфері.",
      "ru":"Александра, для клиенток просто Оля. По образованию техник косметических услуг, стилизацией ногтей занимается с 2007 года и прошла множество обучений в бьюти-сфере.",
      "en":"Aleksandra, Ola to her clients. A qualified beauty technician, she has been doing nails since 2007 and has completed many beauty training courses."},
     {"pl":"Wykonuje manicure i pedicure hybrydowy oraz klasyczny, żelowanie naturalnej płytki i rekonstrukcję paznokci. Przedłuża rzęsy metodą 1:1 i objętościową, robi też hennę i regulację brwi.",
      "uk":"Виконує гібридний і класичний манікюр та педикюр, гелеве покриття натуральної пластини та реконструкцію нігтів. Нарощує вії методом 1:1 та об'ємом, робить також хну і корекцію брів.",
      "ru":"Выполняет гибридный и классический маникюр и педикюр, гелевое покрытие натуральной пластины и реконструкцию ногтей. Наращивает ресницы методом 1:1 и объёмом, делает также хну и коррекцию бровей.",
      "en":"She does gel and classic manicure and pedicure, gel overlays on natural nails and nail repairs. She does 1:1 and volume lash extensions, as well as henna and brow shaping."}]},
 "wiktoria-paznokcie":{
   "role":{"pl":"Stylistka paznokci","uk":"Майстриня манікюру","ru":"Мастер маникюра","en":"Nail stylist"},
   "bio":[
     {"pl":"Stylizacją paznokci zajmuje się od 2014 roku. Wykonuje manicure, przedłużanie paznokci, zdobienia oraz pedicure.",
      "uk":"Стилізацією нігтів займається з 2014 року. Виконує манікюр, нарощування нігтів, дизайн і педикюр.",
      "ru":"Стилизацией ногтей занимается с 2014 года. Выполняет маникюр, наращивание ногтей, дизайн и педикюр.",
      "en":"She has been doing nails since 2014: manicure, nail extensions, nail art and pedicure."}]},
 "julia":{
   "role":{"pl":"Brwi i rzęsy","uk":"Брови та вії","ru":"Брови и ресницы","en":"Brows & lashes"},
   "bio":[
     {"pl":"Specjalizuje się w naturalnej stylizacji brwi oraz przedłużaniu i laminacji rzęs. Kształt i efekt dobiera indywidualnie do rysów twarzy, dbając o zdrowie naturalnych włosków.",
      "uk":"Спеціалізується на природній стилізації брів, нарощуванні та ламінуванні вій. Форму й ефект підбирає індивідуально під риси обличчя, дбаючи про здоров'я натуральних волосків.",
      "ru":"Специализируется на естественной стилизации бровей, наращивании и ламинировании ресниц. Форму и эффект подбирает индивидуально под черты лица, заботясь о здоровье натуральных волосков.",
      "en":"She specialises in natural brow styling and lash extensions and lamination. She matches shape and effect to your features, taking care of the natural hairs."},
     {"pl":"Stawia na precyzję, sterylność i spokojną atmosferę podczas wizyty.",
      "uk":"Робить ставку на точність, стерильність і спокійну атмосферу під час візиту.",
      "ru":"Делает ставку на точность, стерильность и спокойную атмосферу во время визита.",
      "en":"She values precision, sterility and a calm atmosphere during the visit."}]},
 "diana":{
   "role":{"pl":"Makijaż i stylizacja włosów","uk":"Макіяж і укладка волосся","ru":"Макияж и укладка волос","en":"Make-up & hair styling"},
   "bio":[]},
 "oksana":{
   "role":{"pl":"Masaż i przedłużanie włosów","uk":"Масаж і нарощування волосся","ru":"Массаж и наращивание волос","en":"Massage & hair extensions"},
   "bio":[]},
}

# ---- opinie ----
# Opinie klientow. Zrodlo: profil Booksy salonu (business 353903), pobrane
# skryptem sync_reviews.py — 2026-12-05. Cytujemy tylko oceny 5/5, z imieniem
# takim, jakie klient zostawil w Booksy; jezyk oryginalu zaznaczony przy
# kazdej opinii, reszta to tlumaczenie.
# Po dodaniu/usunieciu pozycji przelicz numeracje kluczy rev<i>_* automatycznie
# w flat() — nic recznie sie nie wpisuje.
REVIEWS = [
 {"id":20937261, "who":"Anna",  # oryginal: pl
  "text":{"pl":"Jestem zachwycona. Stopy zadbane, pięknie opracowane. Polecam Panią Emilkę, cudowna dziewczyna.",
    "uk":"Я у захваті. Стопи доглянуті, гарно опрацьовані. Рекомендую пані Емілію, чудова дівчина.",
    "ru":"Я в восторге. Стопы ухоженные, красиво обработаны. Рекомендую пани Эмилию, чудесная девушка.",
    "en":"I'm delighted. My feet are cared for and beautifully done. I recommend Emilia, a wonderful person."},
  "svc":{"pl":"Pedicure hybrydowy + stopy · Emilia","uk":"Гібридний педикюр + стопи · Emilia","ru":"Гибридный педикюр + стопы · Emilia","en":"Gel pedicure + feet · Emilia"}},
 {"id":20545328, "who":"Julita",  # oryginal: pl
  "text":{"pl":"Polecam z całego serducha :) Rzęski mega :) Nawet regulacja brwi bezbolesna :) Pani Ola przecudna kobieta :) Uściski",
    "uk":"Рекомендую від усього серця :) Вії супер :) Навіть корекція брів безболісна :) Пані Оля чудова жінка :) Обіймаю",
    "ru":"Рекомендую от всего сердца :) Реснички супер :) Даже коррекция бровей безболезненная :) Пани Оля прекрасная женщина :) Обнимаю",
    "en":"Recommend with all my heart :) The lashes are amazing :) Even the brow shaping was painless :) Ola is a lovely woman :) Hugs"},
  "svc":{"pl":"Przedłużanie rzęs 5:1 · Ola","uk":"Нарощування вій 5:1 · Ola","ru":"Наращивание ресниц 5:1 · Ola","en":"Lash extensions 5:1 · Ola"}},
 {"id":20481525, "who":"Emilia",  # oryginal: pl
  "text":{"pl":"Pani Viktoria niezastąpiona, jeżeli chodzi o zabiegi na twarz. Nie tylko go wykona, ale dokładnie powie, co trzeba zrobić i jak dbać o cerę, by wyglądać dobrze. Za każdym razem wracam do niej z uśmiechem. Polecam",
    "uk":"Пані Вікторія незамінна, коли йдеться про процедури для обличчя. Не лише зробить процедуру, а й докладно пояснить, що потрібно робити і як доглядати за шкірою, щоб гарно виглядати. Щоразу повертаюся до неї з усмішкою. Рекомендую",
    "ru":"Пани Виктория незаменима, когда речь о процедурах для лица. Не только сделает процедуру, но и подробно объяснит, что нужно делать и как ухаживать за кожей, чтобы хорошо выглядеть. Каждый раз возвращаюсь к ней с улыбкой. Рекомендую",
    "en":"Viktoria is irreplaceable when it comes to facial treatments. She doesn't just do the treatment, she explains exactly what to do and how to care for your skin to look good. I always come back to her with a smile. Recommended"},
  "svc":{"pl":"Redukcja przebarwień · Viktoriia","uk":"Зменшення пігментації · Viktoriia","ru":"Уменьшение пигментации · Viktoriia","en":"Pigmentation reduction · Viktoriia"}},
 {"id":20143619, "who":"Anastasia",  # oryginal: pl
  "text":{"pl":"Bardzo dziękuję za wspaniały manicure! Jestem absolutnie zachwycona efektem — wszystko zostało zrobione bardzo starannie, pięknie i dokładnie tak, jak chciałam. W samym salonie panuje bardzo przyjemna atmosfera. Na pewno do was wrócę!",
    "uk":"Щиро дякую за чудовий манікюр! Я в повному захваті від результату — все зроблено дуже старанно, красиво і саме так, як я хотіла. У салоні дуже приємна атмосфера. Обов'язково повернуся!",
    "ru":"Большое спасибо за замечательный маникюр! Я в полном восторге от результата — всё сделано очень аккуратно, красиво и именно так, как я хотела. В самом салоне очень приятная атмосфера. Обязательно вернусь!",
    "en":"Thank you so much for a wonderful manicure! I'm absolutely delighted with the result — everything was done carefully, beautifully and exactly as I wanted. The salon itself has a lovely atmosphere. I'll definitely be back!"},
  "svc":{"pl":"Odnowa żelowa · Natasha","uk":"Корекція гелю · Natasha","ru":"Коррекция геля · Natasha","en":"Gel refill · Natasha"}},
 {"id":20199519, "who":"Emilia",  # oryginal: pl
  "text":{"pl":"Pani wykonująca zabieg jest bardzo miła, wszystko wykonane starannie, super atmosfera. Polecam",
    "uk":"Майстриня дуже приємна, все зроблено старанно, чудова атмосфера. Рекомендую",
    "ru":"Мастер очень приятная, всё сделано аккуратно, отличная атмосфера. Рекомендую",
    "en":"The stylist is very kind, everything was done carefully, great atmosphere. Recommended"},
  "svc":{"pl":"Pedicure hybrydowy · Ola","uk":"Гібридний педикюр · Ola","ru":"Гибридный педикюр · Ola","en":"Gel pedicure · Ola"}},
 {"id":19202460, "who":"Bożena",  # oryginal: pl
  "text":{"pl":"Żelowanie paznokci przez Emilkę — usługa przeprowadzona profesjonalnie, w warunkach najwyższej higieny, ze starannością. Polecam panią Emilię.",
    "uk":"Гелеве покриття нігтів у Емілії — послуга виконана професійно, з найвищим рівнем гігієни та старанністю. Рекомендую пані Емілію.",
    "ru":"Гелевое покрытие ногтей у Эмилии — услуга выполнена профессионально, с высочайшей гигиеной и аккуратностью. Рекомендую пани Эмилию.",
    "en":"Gel nails by Emilia — done professionally, with the highest hygiene standards and great care. I recommend Emilia."},
  "svc":{"pl":"Odnowa żelowa · Emilia","uk":"Корекція гелю · Emilia","ru":"Коррекция геля · Emilia","en":"Gel refill · Emilia"}},
]

def flat():
    """Splaszczony slownik {key: {pl,uk,ru,en}} do translations.js."""
    d = dict(UI)
    for slug, c in CAT.items():
        for f in ("name", "tag", "lead", "intro"):
            d[f"cat_{slug}_{f}"] = c[f]
    for slug, mm in MASTER.items():
        d[f"role_{slug}"] = mm["role"]
        for i, p in enumerate(mm["bio"]):
            d[f"bio_{slug}_{i}"] = p
    for i, rv in enumerate(REVIEWS):
        d[f"rev{i}_text"] = rv["text"]
        d[f"rev{i}_svc"] = rv["svc"]
    return d
