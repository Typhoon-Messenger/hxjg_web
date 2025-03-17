from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
class Planning_level(models.Model):
    name = models.CharField(max_length=20,verbose_name='规划级别')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = '规划级别'
        verbose_name_plural = verbose_name

class Planning_type(models.Model):
    name = models.CharField(max_length=20,verbose_name='规划类型')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = '规划类型'
        verbose_name_plural = verbose_name


class ArticleCategory(models.Model):
    name = models.CharField(max_length=200,verbose_name='标签名称')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = '文章分类'
        verbose_name_plural = verbose_name

class Article(models.Model):
    title = models.CharField(max_length=200,verbose_name='文章标题')
    content = models.TextField(verbose_name='文章内容')
    pub_time = models.DateTimeField(auto_now_add=True,verbose_name='发布时间')
    category = models.ForeignKey(ArticleCategory,on_delete=models.CASCADE,verbose_name='文章分类')
    author = models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='文章作者')
    planning_level = models.ForeignKey(Planning_level,on_delete=models.CASCADE,default=1)
    planning_type = models.ForeignKey(Planning_type,on_delete=models.CASCADE,default=1)
    
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = '文章'
        verbose_name_plural = verbose_name
        ordering = ['-pub_time']

class ArticleComment(models.Model):
    content = models.TextField(verbose_name='评论内容')
    pub_time = models.DateTimeField(auto_now_add=True,verbose_name='发布时间')
    article = models.ForeignKey(Article,on_delete=models.CASCADE,verbose_name='对应文章',default=1,related_name='comments')
    author = models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='对应作者',default=1)
    
    class Meta:
        verbose_name = '文章评论'
        verbose_name_plural = verbose_name
        ordering = ['-pub_time']
    
