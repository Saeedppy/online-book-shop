from django.db import models
from account_module.models import User

# Create your models here.



class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)
    image = models.ImageField(upload_to="images",null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name="دسته بندی"
        verbose_name_plural="دسته بندی ها "





class Product(models.Model):
    title = models.CharField(max_length=500)
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to="images", null=True, blank=True)
    category = models.ManyToManyField(Category,verbose_name="دسته بندی",related_name="product_categories",blank=True)
    pdf_book = models.FileField(upload_to="pdf_books",verbose_name="فایل کتاب ",null=True,blank=True)
    author = models.CharField(max_length=200)
    published_date = models.DateTimeField(auto_now_add=True)
    description = models.TextField(null=True,blank=True)
    page_count = models.IntegerField(null=True,blank=True)
    price = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'محصول '
        verbose_name_plural = 'محصولات '
