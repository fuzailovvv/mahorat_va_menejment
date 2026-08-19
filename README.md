# Mahorat-va-management 🎯

**Mahorat-va-management** — bu Django asosida ishlab chiqilgan web-loyiha bo‘lib, foydalanuvchilar turli **event**lar (tadbirlar) yaratishi va ular uchun ro‘yxatdan o‘tishi (registratsiya) mumkin.

---

## 📌 Asosiy imkoniyatlar

- Foydalanuvchilar yangi eventlar yaratishi
- Foydalanuvchilar eventlarga ro‘yxatdan o‘tishi (registratsiya)
- JWT asosida autentifikatsiya
- Swagger orqali API hujjatlari
- Django admin paneli orqali event va foydalanuvchilarni boshqarish

---

## 🛠 Texnologiyalar

- **Backend**: Django, Django REST Framework
- **Autentifikatsiya**: JWT (`djangorestframework-simplejwt`)
- **Ma'lumotlar bazasi**: SQLite (default)
- **API hujjatlari**: Swagger (drf_yasg)
- **Virtual muhit**: `venv` (yoki boshqa virtual environment)

---

## 🚀 Loyihani ishga tushurish

Quyidagi bosqichlar orqali loyihani lokalda ishga tushiring:

1. Repozitoriyani klon qiling:
   ```bash
   git clone https://github.com/Gammbity/Mahorat-va-management.git
   cd mahorat-va-management
2. Virtual muhit yarating va faollashtiring:

python3 -m venv env
source env/bin/activate  # Windowsda: env\Scripts\activate

3. Kerakli kutubxonalarni o‘rnating:

pip install -r requirements.txt

4. Migratsiyalarni bajaring:

python manage.py migrate

5. Superuser yarating:

python manage.py createsuperuser

6. Serverni ishga tushiring:

python manage.py runserver# mahorat_va_menejment
