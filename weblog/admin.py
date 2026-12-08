from django.contrib import admin
from .models import *

# Register your models here.

class ArticleAdmin(admin.ModelAdmin):
    list_display=('title','date_added','status')
    list_filter=('title','date_added','status',)
    search_fields=('title','description')
    prepopulated_fields={'slug':('title',)}
    list_editable=['status']


admin.site.register(Article,ArticleAdmin)







