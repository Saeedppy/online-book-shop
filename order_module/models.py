from django.db import models
from account_module.models import User
from product_module.models import *
# Create your models here.


class Customer(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,verbose_name="مشتری")
    phone = models.CharField(max_length=15,blank=True,null=True,verbose_name='شماره تلفن')
    birth_date = models.DateField(blank=True,null=True,verbose_name='تاریخ تولد')

    class Meta:
        verbose_name="مشتری"
        verbose_name_plural="مشتری ها"

    def __str__(self):
        return  self.user.get_full_name() or self.user.username


class Cart(models.Model):
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE,verbose_name='مشتری')
    created_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False,verbose_name='پرداخت شده؟')
    payment_date = models.DateTimeField(blank=True,null=True)


    def __str__(self):
        return str(self.customer.user)
    

    def calculate_total_price(self):
        total_amount=0
        if self.is_paid:
            for item in self.items.all():
                total_amount += item.quantity * item.final_price 
    
        else:
            for item in self.items.all():
                total_amount += item.quantity * item.product.price 
        return total_amount

    class Meta:
        verbose_name="سبد خرید"
        verbose_name_plural="سبدهای خرید"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE,verbose_name='سبد خرید',related_name='items' )
    product = models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='محصول',related_name="products" )
    quantity = models.PositiveIntegerField(default=1)
    final_price = models.PositiveIntegerField(null=True,blank=True)


    @property
    def get_total_price(self):
        sum = self.product.price * self.quantity 
        return sum 


    def __str__(self):
        return self.product.title

    class Meta:
        verbose_name = " کتاب خریداری شده"
        verbose_name_plural = "کتاب هاب خریداری شده "





    









