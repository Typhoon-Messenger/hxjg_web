from django.contrib import admin
from django.urls import path,include
from . import views

app_name = 'jgauth'

urlpatterns = [
    path('login',views.JG_login,name="login"),
    path('logout',views.JG_logout,name='logout'),
    path('register',views.register,name="register"),
    path('captcha',views.send_email_captcha,name='send_email_captcha'),
]
