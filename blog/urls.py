from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register('posts', PostViewSet, basename='posts')

urlpatterns = [
    path('', include(router.urls)),  # مسیرهای CRUD پست‌ها
    path('register/', RegisterView.as_view(), name='register'),  # ثبت‌نام کاربر
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  # لاگین (JWT)
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # رفرش توکن
]
