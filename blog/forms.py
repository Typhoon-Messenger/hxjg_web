from django import forms
from .models import *

class PubBlog_Form(forms.Form):
    title = forms.CharField(min_length=2,max_length=200)
    content = forms.CharField(min_length=2)
    category = forms.IntegerField()
    planning_level_form = forms.IntegerField()
    planning_type_form = forms.IntegerField()
    
class PubComment_Form(forms.Form):
    article_id = forms.CharField(min_length=1)
    content = forms.CharField(min_length=2,max_length=100)
