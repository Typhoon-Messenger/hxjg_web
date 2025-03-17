from django.shortcuts import render,HttpResponse,redirect,reverse
from django.http.response import JsonResponse
from django.urls.base import reverse_lazy
from django.contrib.auth.decorators import *
from django.views.decorators.http import *
from .models import *
from .forms import *
from django.db.models import Q
# Create your views here.
def index(request):
    articles = Article.objects.all()
    # return render(request,"index.html",context={'articles':articles,'user':request.user})
    return render(request,"index.html",context={'articles':articles,'title':'首页'})

def detail(request,article_id):
    try:
        article = Article.objects.get(pk=article_id)
    except:
        article = None
    return render(request,"detail.html",context={'article':article,})

# 用django.contrib.auth.decorators中的装饰器来检测是否登录
# 没登录就限制访问PUB_BLOG并跳转到login页面
@require_http_methods(['GET','POST'])
@login_required(login_url=reverse_lazy('jgauth:login'))
def pub_blog(request):
    if request.method == 'GET':
        categories = ArticleCategory.objects.all()
        planning_levels = Planning_level.objects.all()
        planning_types = Planning_type.objects.all()
        print(planning_types)
        return render(request,"pub_blog.html",context={
            "categories":categories,
            'planning_levels':planning_levels,
            'planning_types':planning_types})
    else:
        form = PubBlog_Form(request.POST)
        if form.is_valid():
            try:
                title_form = form.cleaned_data.get('title')
                content_form = form.cleaned_data.get('content')
                # category_form = form.cleaned_data.get('category')
                
                category_id = form.cleaned_data.get('category')
                category_obj = ArticleCategory.objects.get(id=category_id)  # 获取实例
                
                planning_level_id = form.cleaned_data.get('planning_level_form')
                planning_level_obj = Planning_level.objects.get(id=planning_level_id)
                
                planning_type_id = form.cleaned_data.get('planning_type_form')
                planning_type_obj = Planning_type.objects.get(id=planning_type_id)
                # print(f"{title_form},{category_obj},{planning_level_id}")
                article = Article.objects.create(title=title_form,
                                    content=content_form,
                                    category=category_obj,
                                    planning_type=planning_type_obj,
                                    planning_level=planning_level_obj,
                                    author=request.user)
                return JsonResponse({'code':200,'message':'ok','data':{'article_id':article.id}})
            except:
                return JsonResponse({'code':400,'message':'error'})
        else:
            print(form.errors)
            return JsonResponse({'code':400,'message':'error'})
        
@require_http_methods(['POST'])
@login_required()
def send_comment(request):
    if request.method == 'POST':
        form = PubComment_Form(request.POST)
        if form.is_valid():
            article_id = form.cleaned_data.get('article_id')
            article_obj = Article.objects.get(id=article_id)
            try:
                article_id = form.cleaned_data.get('article_id')
                article_obj = Article.objects.get(id=article_id)
                content = form.cleaned_data.get('content')
                            
                articleComment = ArticleComment.objects.create(
                    content=content,
                    article=article_obj,
                    author=request.user
                )
                
            except:
                return JsonResponse({'code':400,'message':'验证失败'})

        else:
            print(form.errors)
            return JsonResponse({'code':400,'message':'验证失败'})
    
        return redirect(reverse('blog:blog_detail',kwargs={'article_id':article_id}))
    
def search_article(request):
    q = request.GET.get('q')
    articles = Article.objects.filter(Q(title__icontains=q)|Q(content__icontains=q)).all()
    return render(request,'index.html',context={'articles':articles,'title':'搜索'})

def test(request):
    return render(request,'test.html')