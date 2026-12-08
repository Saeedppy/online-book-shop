from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Sum,F
from .models import Cart,CartItem
from crm.models import CRMProfile


@receiver(post_save, sender=CartItem)
def update_lifetime_value(sender,instance,**kwargs):
    customer = instance.cart.customer

    total = Cart.objects.filter(customer=customer,is_paid=True).aggregate(total=Sum(F('items__final_price') * F('items__quantity')))['total'] or 0

    profile, created = CRMProfile.objects.get_or_create(customer=customer)
    profile.lifetime_value = total
    profile.save()


