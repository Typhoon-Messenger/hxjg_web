from django.contrib import admin
from .models import *
# Register your models here.
class Admin_Planning_level(admin.ModelAdmin):
    list_display = ['name']

class Admin_Planning_type(admin.ModelAdmin):
    list_display = ['name']
    
class Admin_ArticleCategory(admin.ModelAdmin):
    list_display = ['name']
    
class Admin_Article(admin.ModelAdmin):
    list_display = ['title','content','category','author','pub_time','planning_level','planning_type']

class Admin_ArticleComment(admin.ModelAdmin):
    list_display = ['content','pub_time','article','author']
    
admin.site.register(Planning_level,Admin_Planning_level)
admin.site.register(Planning_type,Admin_Planning_type)
admin.site.register(ArticleCategory,Admin_ArticleCategory)
admin.site.register(Article,Admin_Article)
admin.site.register(ArticleComment,Admin_ArticleComment)
