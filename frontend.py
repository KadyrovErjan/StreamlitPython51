import streamlit as st
import pandas as pd

# --- 1. НАСТРОЙКА СТРАНИЦЫ ---
st.set_page_config(
    page_title="AutoMarket — Продажа автомобилей",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Кастомный CSS для улучшения внешнего вида карточек и кнопок
st.markdown("""
    <style>
    .car-card {
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 20px;
        background-color: #ffffff;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    .price-tag {
        font-size: 22px;
        font-weight: 700;
        color: #1f77b4;
        margin: 8px 0;
    }
    .spec-badge {
        display: inline-block;
        background-color: #f0f2f6;
        color: #31333F;
        padding: 4px 10px;
        border-radius: 15px;
        font-size: 13px;
        margin-right: 6px;
        margin-bottom: 6px;
    }
    </style>
""", unsafe_allow_html=True)

# --- 2. ИНИЦИАЛИЗАЦИЯ ДАННЫХ (SESSION STATE) ---
# Используем session_state, чтобы добавленные пользователем авто сохранялись во время работы сайта
if "cars" not in st.session_state:
    st.session_state.cars = [
        {
            "id": 1,
            "brand": "Toyota",
            "model": "Camry 70",
            "year": 2021,
            "price": 28500,
            "mileage": 45000,
            "body": "Седан",
            "transmission": "Автомат",
            "fuel": "Бензин 2.5",
            "color": "Белый жемчуг",
            "image": "https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?auto=format&fit=crop&w=800&q=80",
            "description": "Идеальное состояние, один владелец, полная история обслуживания. Комплектация Prestige."
        },
        {
            "id": 2,
            "brand": "BMW",
            "model": "X5 G05",
            "year": 2020,
            "price": 54000,
            "mileage": 62000,
            "body": "Внедорожник",
            "transmission": "Автомат",
            "fuel": "Дизель 3.0",
            "color": "Черный",
            "image": "https://images.unsplash.com/photo-1555215695-3004980ad54e?auto=format&fit=crop&w=800&q=80",
            "description": "M-пакет, пневмоподвеска, панорамная крыша, лазерные фары, аудиосистема Harman/Kardon."
        },
        {
            "id": 3,
            "brand": "Hyundai",
            "model": "Tucson",
            "year": 2022,
            "price": 24900,
            "mileage": 28000,
            "body": "Кроссовер",
            "transmission": "Автомат",
            "fuel": "Бензин 2.0",
            "color": "Серый",
            "image": "https://images.unsplash.com/photo-1633695462519-068d7024461d?auto=format&fit=crop&w=800&q=80",
            "description": "На гарантии, без ДТП и окрасов. Камеры 360, подогрев всех сидений и руля."
        },
        {
            "id": 4,
            "brand": "Kia",
            "model": "K5",
            "year": 2021,
            "price": 22500,
            "mileage": 51000,
            "body": "Седан",
            "transmission": "Автомат",
            "fuel": "Бензин 2.5",
            "color": "Синий",
            "image": "https://images.unsplash.com/photo-1619767886558-efdc259cde1a?auto=format&fit=crop&w=800&q=80",
            "description": "Стильный дизайн, цифровая приборная панель, удержание в полосе, адаптивный круиз-контроль."
        },
        {
            "id": 5,
            "brand": "Tesla",
            "model": "Model 3 Long Range",
            "year": 2022,
            "price": 34000,
            "mileage": 19000,
            "body": "Седан",
            "transmission": "Робот / Редуктор",
            "fuel": "Электро",
            "color": "Красный",
            "image": "https://images.unsplash.com/photo-1560958089-b8a1929cea89?auto=format&fit=crop&w=800&q=80",
            "description": "Полный привод, запас хода до 550 км, автопилот, тепловой насос."
        },
        {
            "id": 6,
            "brand": "Mercedes-Benz",
            "model": "E-Class W213",
            "year": 2019,
            "price": 36500,
            "mileage": 74000,
            "body": "Седан",
            "transmission": "Автомат",
            "fuel": "Бензин 2.0",
            "color": "Серебристый",
            "image": "https://images.unsplash.com/photo-1618843479313-40f8afb4b4d8?auto=format&fit=crop&w=800&q=80",
            "description": "AMG Line, доводчики дверей, атмосферная подсветка салона 64 цвета, идеальное техническое состояние."
        }
    ]

if "favorites" not in st.session_state:
    st.session_state.favorites = []

# --- 3. ФУНКЦИЯ МОДАЛЬНОГО ОКНА ДЛЯ ЗАЯВКИ ---
@st.dialog("Заявка на просмотр / тест-драйв")
def contact_modal(car):
    st.write(f"Вы выбрали: **{car['brand']} {car['model']} ({car['year']} г.)**")
    st.write(f"Стоимость: **${car['price']:,}**")
    st.divider()
    with st.form("lead_form"):
        name = st.text_input("Ваше имя", placeholder="Иван")
        phone = st.text_input("Номер телефона", placeholder="+996 (555) 12-34-56")
        visit_date = st.date_input("Удобная дата визита")
        comment = st.text_area("Комментарий (необязательно)", placeholder="Хочу записаться на тест-драйв...")

        submitted = st.form_submit_button("Отправить заявку", type="primary", use_container_width=True)
        if submitted:
            if not name or not phone:
                st.error("Пожалуйста, укажите имя и телефон!")
            else:
                st.success(f"Спасибо, {name}! Менеджер свяжется с вами по номеру {phone} в течение 10 минут.")

# --- 4. БОКОВАЯ ПАНЕЛЬ (НАВИГАЦИЯ И ФИЛЬТРЫ) ---
with st.sidebar:
    st.title("🚘 AutoMarket")
    st.caption("Проверенные автомобили с пробегом и без")

    menu = st.radio(
        "Навигация:",
        ["🛒 Каталог авто", "🧮 Кредитный калькулятор", "➕ Продать авто", "❤️ Избранное"],
        label_visibility="collapsed"
    )

    st.divider()

    # Фильтры отображаем только если открыт каталог
    if menu == "🛒 Каталог авто":
        st.subheader("🔍 Фильтры поиска")

        search_query = st.text_input("Поиск по марке или модели", placeholder="Например: Camry")

        all_brands = ["Все"] + sorted(list(set(c["brand"] for c in st.session_state.cars)))
        selected_brand = st.selectbox("Марка", all_brands)

        min_p = min(c["price"] for c in st.session_state.cars)
        max_p = max(c["price"] for c in st.session_state.cars)
        price_range = st.slider(
            "Цена ($)",
            min_value=0,
            max_value=int(max_p + 10000),
            value=(0, int(max_p + 10000)),
            step=1000
        )

        all_bodies = sorted(list(set(c["body"] for c in st.session_state.cars)))
        selected_bodies = st.multiselect("Тип кузова", all_bodies, default=all_bodies)

        sort_by = st.selectbox(
            "Сортировка",
            ["По умолчанию", "Сначала дешевле", "Сначала дороже", "Сначала новее"]
        )

# --- 5. ВСПОМОГАТЕЛЬНАЯ ФУНКЦИЯ ОТРИСОВКИ КАРТОЧКИ ---
def render_car_card(car, col):
    with col:
        with st.container(border=True):
            st.image(car["image"], use_container_width=True)
            st.subheader(f"{car['brand']} {car['model']}")
            st.markdown(f"<div class='price-tag'>${car['price']:,}</div>", unsafe_allow_html=True)

            # Бейджи с характеристиками
            st.markdown(
                f"""
                <span class='spec-badge'>📅 {car['year']} г.</span>
                <span class='spec-badge'>🛣️ {car['mileage']:,} км</span>
                <span class='spec-badge'>⚙️ {car['transmission']}</span>
                <span class='spec-badge'>⛽ {car['fuel']}</span>
                """,
                unsafe_allow_html=True
            )

            with st.expander("Подробнее об авто"):
                st.write(f"**Кузов:** {car['body']} | **Цвет:** {car['color']}")
                st.write(car["description"])

            btn_col1, btn_col2 = st.columns([3, 1])
            with btn_col1:
                if st.button("Оставить заявку", key=f"buy_{car['id']}", type="primary", use_container_width=True):
                    contact_modal(car)
            with btn_col2:
                is_fav = car["id"] in st.session_state.favorites
                fav_label = "💔" if is_fav else "❤️"
                if st.button(fav_label, key=f"fav_{car['id']}", use_container_width=True, help="В избранное"):
                    if is_fav:
                        st.session_state.favorites.remove(car["id"])
                    else:
                        st.session_state.favorites.append(car["id"])
                    st.rerun()

# --- 6. ОСНОВНОЙ КОНТЕНТ СТРАНИЦ ---

# СТРАНИЦА 1: КАТАЛОГ АВТО
if menu == "🛒 Каталог авто":
    st.title("Каталог автомобилей в наличии")

    # Применение фильтров
    filtered_cars = []
    for c in st.session_state.cars:
        if search_query and search_query.lower() not in f"{c['brand']} {c['model']}".lower():
            continue
        if selected_brand != "Все" and c["brand"] != selected_brand:
            continue
        if not (price_range[0] <= c["price"] <= price_range[1]):
            continue
        if c["body"] not in selected_bodies:
            continue
        filtered_cars.append(c)

    # Сортировка
    if sort_by == "Сначала дешевле":
        filtered_cars.sort(key=lambda x: x["price"])
    elif sort_by == "Сначала дороже":
        filtered_cars.sort(key=lambda x: x["price"], reverse=True)
    elif sort_by == "Сначала новее":
        filtered_cars.sort(key=lambda x: x["year"], reverse=True)

    # Метрики сверху
    m1, m2, m3 = st.columns(3)
    m1.metric("Найдено авто", f"{len(filtered_cars)} шт.")
    if filtered_cars:
        avg_price = int(sum(c["price"] for c in filtered_cars) / len(filtered_cars))
        min_price = min(c["price"] for c in filtered_cars)
        m2.metric("Минимальная цена", f"${min_price:,}")
        m3.metric("Средняя цена", f"${avg_price:,}")

    st.divider()

    # Вывод сеткой по 3 карточки в ряд
    if not filtered_cars:
        st.warning("По вашим параметрам автомобилей не найдено. Попробуйте сбросить фильтры.")
    else:
        cols = st.columns(3)
        for idx, car in enumerate(filtered_cars):
            render_car_card(car, cols[idx % 3])

# СТРАНИЦА 2: КРЕДИТНЫЙ КАЛЬКУЛЯТОР
elif menu == "🧮 Кредитный калькулятор":
    st.title("🧮 Калькулятор автокредита")
    st.write("Рассчитайте комфортный ежемесячный платеж для покупки автомобиля.")

    col_calc1, col_calc2 = st.columns([1, 1], gap="large")

    with col_calc1:
        car_choice = st.selectbox(
            "Выберите автомобиль из каталога (или укажите свою цену):",
            ["Своя стоимость"] + [f"{c['brand']} {c['model']} (${c['price']:,})" for c in st.session_state.cars]
        )

        default_price = 25000
        if car_choice != "Своя стоимость":
            selected_idx = [f"{c['brand']} {c['model']} (${c['price']:,})" for c in st.session_state.cars].index(car_choice)
            default_price = st.session_state.cars[selected_idx]["price"]

        car_price = st.number_input("Стоимость автомобиля ($)", min_value=1000, max_value=300000, value=default_price, step=500)
        down_payment_pct = st.slider("Первоначальный взнос (%)", min_value=10, max_value=80, value=20, step=5)
        months = st.select_slider("Срок кредита (месяцев)", options=[12, 24, 36, 48, 60, 72], value=36)
        interest_rate = st.slider("Годовая процентная ставка (%)", min_value=5.0, max_value=30.0, value=14.5, step=0.5)

    with col_calc2:
        down_payment = car_price * (down_payment_pct / 100)
        loan_amount = car_price - down_payment
        monthly_rate = (interest_rate / 100) / 12

        # Формула аннуитетного платежа
        monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
        total_payment = monthly_payment * months
        overpayment = total_payment - loan_amount

        with st.container(border=True):
            st.subheader("Результаты расчета")
            st.metric("Ежемесячный платеж", f"${monthly_payment:,.2f} / мес.")
            st.divider()
            st.write(f"**Первоначальный взнос:** ${down_payment:,.2f}")
            st.write(f"**Сумма кредита:** ${loan_amount:,.2f}")
            st.write(f"**Переплата по процентам:** ${overpayment:,.2f}")
            st.write(f"**Общая сумма выплат:** ${total_payment + down_payment:,.2f}")

            # Небольшая визуализация соотношения
            chart_data = pd.DataFrame({
                "Категория": ["Первоначальный взнос", "Тело кредита", "Проценты"],
                "Сумма ($)": [down_payment, loan_amount, overpayment]
            })
            st.bar_chart(chart_data, x="Категория", y="Сумма ($)", color="#1f77b4")

# СТРАНИЦА 3: ПРОДАТЬ АВТО (ДОБАВЛЕНИЕ В КАТАЛОГ)
elif menu == "➕ Продать авто":
    st.title("➕ Разместить объявление о продаже")
    st.write("Заполните форму ниже, и ваш автомобиль сразу появится в общем каталоге.")

    with st.form("add_car_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            brand = st.text_input("Марка *", placeholder="Например: Lexus")
            model = st.text_input("Модель *", placeholder="Например: RX 350")
            year = st.number_input("Год выпуска *", min_value=1990, max_value=2026, value=2020)
            price = st.number_input("Цена ($) *", min_value=500, max_value=500000, value=30000, step=500)
        with c2:
            mileage = st.number_input("Пробег (км) *", min_value=0, max_value=1000000, value=50000, step=1000)
            body = st.selectbox("Тип кузова", ["Седан", "Кроссовер", "Внедорожник", "Хэтчбек", "Купе", "Универсал"])
            transmission = st.selectbox("Коробка передач", ["Автомат", "Механика", "Вариатор", "Робот"])
            fuel = st.text_input("Двигатель / Топливо", placeholder="Бензин 3.5", value="Бензин 2.0")

        color = st.text_input("Цвет", value="Черный")
        image_url = st.text_input(
            "Ссылка на фото (URL)",
            value="https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=800&q=80"
        )
        description = st.text_area("Описание автомобиля", placeholder="Расскажите о комплектации, состоянии и обслуживании...")

        submit_car = st.form_submit_button("Опубликовать объявление", type="primary")

        if submit_car:
            if not brand or not model:
                st.error("Поля «Марка» и «Модель» обязательны для заполнения!")
            else:
                new_id = max(c["id"] for c in st.session_state.cars) + 1
                st.session_state.cars.append({
                    "id": new_id,
                    "brand": brand.strip(),
                    "model": model.strip(),
                    "year": int(year),
                    "price": int(price),
                    "mileage": int(mileage),
                    "body": body,
                    "transmission": transmission,
                    "fuel": fuel,
                    "color": color,
                    "image": image_url,
                    "description": description or "Описание от владельца не добавлено."
                })
                st.success(f"Автомобиль {brand} {model} успешно добавлен в каталог!")

# СТРАНИЦА 4: ИЗБРАННОЕ
elif menu == "❤️ Избранное":
    st.title("❤️ Избранные автомобили")
    fav_cars = [c for c in st.session_state.cars if c["id"] in st.session_state.favorites]

    if not fav_cars:
        st.info("У вас пока нет избранных автомобилей. Нажмите ❤️ на карточке в каталоге, чтобы сохранить авто.")
    else:
        cols = st.columns(3)
        for idx, car in enumerate(fav_cars):
            render_car_card(car, cols[idx % 3])