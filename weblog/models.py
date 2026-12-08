from django.db import models

# Create your models here.

class Article(models.Model):
    title=models.CharField(max_length=250,verbose_name="عنوان") 
    slug=models.SlugField(unique=True,verbose_name="عنوان در url")
    image=models.ImageField(upload_to="images/",verbose_name="تصویر مقاله",null=True)
    description=models.TextField(verbose_name="متن مقاله")
    date_added=models.DateTimeField(auto_now_add=True,verbose_name="تاریخ ایجاد")
    status=models.BooleanField(verbose_name="آیا نماش داده شود؟")


    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name="مقاله"
        verbose_name_plural="مقالات"
        ordering = ['-date_added']


class Comment(models.Model):
    name=models.CharField(max_length=250,verbose_name="نام")
    email=models.EmailField(verbose_name="ایمیل")
    message=models.TextField(verbose_name="متن پیام")  
    date_added=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name="کامنت مقاله"
        verbose_name_plural="کامنت های مقاله"







