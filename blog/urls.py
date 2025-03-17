from django.contrib import admin
from django.urls import path,include
from . import views

app_name = 'blog'

urlpatterns = [
    path('',views.index,name="index"),
    path('blog/detail/<int:article_id>',views.detail,name="blog_detail"),
    path('blog/pub',views.pub_blog,name='pub_blog'),
    path('blog/comment/pub',views.send_comment,name='pub_comment'),
    path('search',views.search_article,name='search_acticle'),
    path('test',views.test,name='test'),
]
