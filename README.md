# Django REST API Project - تمرین کارآموزی

## توضیح پروژه
    این پروژه تمرین دوم کارآموزی است و بر اساس پروژه فروشگاه آنلاین ایجاد شده است.  
    تمام APIها با استفاده از **Django REST Framework** و **JWT** پیاده‌سازی شده‌اند.  

ویژگی‌های پروژه:
    - مدیریت کاربران با ثبت‌نام و JWT Authentication
    - مدیریت پست‌ها (CRUD) با Permissionهای مناسب
    - فیلتر، جستجو و مرتب‌سازی پست‌ها
    - استفاده از Serializerها برای اعتبارسنجی و ساخت داده‌ها
    - تمیز و قابل توسعه برای آینده

---

## نصب و راه‌اندازی

### ۱. کلون کردن پروژه:
```bash
    git clone <URL_REPOSITORY>
    cd <PROJECT_FOLDER>

#۲. ایجاد و فعال کردن محیط مجازی:
    python -m venv venv
    source venv/bin/activate  # برای لینوکس / مک
    venv\Scripts\activate     # برای ویندوز



۳. نصب پکیج‌ها:
    pip install -r requirements.txt


۴. اعمال migrations:
    python manage.py makemigrations
    python manage.py migrate


۵. اجرای سرور:
    python manage.py runserver


#نکات فنی

Serializerها:

    PostSerializer → مدیریت CRUD پست‌ها

    RegisterSerializer → ثبت‌نام کاربر و اعتبارسنجی

Permissions:

    IsOwnerOrReadOnly → فقط صاحب پست می‌تواند ویرایش/حذف کند

    IsAuthenticatedOrReadOnly → کاربران ناشناس فقط می‌توانند مشاهده کنند

JWT Authentication:

    پس از ثبت‌نام، کاربر توکن Refresh و Access دریافت می‌کند

    توکن Access برای دسترسی به APIهای محافظت شده استفاده می‌شود

Database:

    می‌توانید از SQLite (پیشفرض Django) یا هر پایگاه داده دلخواه استفاده کنید