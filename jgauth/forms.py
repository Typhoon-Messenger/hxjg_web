from django import forms
from django.contrib.auth import get_user_model
from .models import *
User = get_user_model()

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=10,min_length=2,error_messages={
        'required':'用户名不能为空',
        'max_length':'用户名长度限制在2~10之间',
        'min_length':'用户名长度限制在2~10之间'
    })
    email = forms.EmailField(error_messages={
        'required':'邮箱不能为空',
        'invalid':'邮箱格式错误'
    })
    captcha = forms.CharField(max_length=4,min_length=4,error_messages={
        'required':'验证码不能为空',
        'max_length':'验证码长度异常',
        'min_length':'验证码长度异常'
    })
    password = forms.CharField(min_length=6,max_length=16,error_messages={
        'min_length':'密码过短',
        'max_length':'密码过长'
    })
    
    # def clean_username(self):
    #     username = self.cleaned_data.get('username')
    #     username_exists = User.objects.filter(username__iexact=username).exists()
    #     if username_exists:
    #         raise forms.ValidationError('用户名已存在')
    #     return username
    
    def clean_email(self):
        email = self.cleaned_data.get('email').replace(' ','')
        # 利用iexact统统给我变小写  |   exists()是Django 查询集的优化方法，用于判断查询结果是否存在至少一条记录
        email_exists = User.objects.filter(email__iexact=email).exists()
        if email_exists == True :
            raise forms.ValidationError('邮箱已存在')
        return email
    
    def clean_captcha(self):
        captcha = self.cleaned_data.get('captcha').replace(' ','')
        email = self.cleaned_data.get('email')
        captcha_model = CaptchaModel.objects.filter(email=email,captcha=captcha).first()
        
        if not captcha_model:
            raise forms.ValidationError('验证码错误')
        captcha_model.delete()
        return captcha
    
class LoginForm(forms.Form):
    email = forms.EmailField(error_messages={
        'required':'邮箱不能为空',
        'invalid':'邮箱格式错误'
    })
    password = forms.CharField(min_length=6,max_length=16,error_messages={
        'min_length':'密码过短',
        'max_length':'密码过长'
    })
    remember = forms.IntegerField(required=False)
    