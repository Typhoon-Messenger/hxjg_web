from django.shortcuts import render,reverse,redirect
from django.http.response import JsonResponse
from django.core.mail import send_mail
from .models import *
from .forms import *
import random,string
from django.views.decorators.http import require_http_methods
from django.contrib.auth import *

User = get_user_model()   # 用Django自带的user模型

# Create your views here.
@require_http_methods(['GET','POST'])
def JG_login(request):
    if request.method == 'GET':
        return render(request,'login.html')
    else:
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            remember = form.cleaned_data.get('remember')
            user = User.objects.filter(email=email).first()
            if user and user.check_password(password):
                login(request,user) # django自带的login函数
                if not remember:
                    # 若用户不选择记住，则设置过期时间为0
                    request.session.set_expiry(0)
                return redirect('/')
        else:
            return redirect(reverse('jgauth:login'))
            

@require_http_methods(['GET','POST'])
def register(request):
    if request.method == 'GET':
        return render(request,'register.html')
    else:
        form = RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            User.objects.create_user(email=email,username=username,password=password)
            # return HttpResponse('ok')
            return redirect(reverse('jgauth:login'))
        else:
            print(form.errors.as_data())
            return redirect(reverse('jgauth:register'))
            
def send_email_captcha(request):
    email = request.GET.get('email').replace(' ','')
    print(email)
    if not email:
        return JsonResponse({"code":400,"message":'email参数不能为空！'})
    captcha = ''.join(random.sample(string.digits,4))
    
    # 更新或创建记录，email是查找对象，如果email不存在就创建一个email，defaults用于指定要更新或创建的字段
    captcha_model = CaptchaModel.objects.update_or_create(email=email,defaults={'captcha':captcha})
    
    email_title = '验证码-华夏建规'
    email_msg = f"您好，您的验证码是：{captcha}"
    send_mail(email_title,message=email_msg,recipient_list=[email],from_email=None)
    return JsonResponse({"code":200,"message":'邮箱验证码发送成功！'})

def JG_logout(request):
    logout(request)
    return redirect('/')