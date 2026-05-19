from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView
from .views import SignupAPIView, LoginAPIView, LogoutAPIView, ProfileAPIView



urlpatterns = [
    path("signup/", SignupAPIView.as_view(), name="jwt-signup"),
    path("login/", LoginAPIView.as_view(), name="jwt-login"),
    path("logout/", LogoutAPIView.as_view(), name="jwt-logout"),
    path("profile/", ProfileAPIView.as_view(), name="jwt-profile"),

    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("token/verify/", TokenVerifyView.as_view(), name="token-verify"),
]
