from django.shortcuts import render
from django.views import View
from django.views.generic import View
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum,Count,Q
from django.utils import timezone
from datetime import timedelta
from order_module.models import *
from .models import *
from django.core.paginator import Paginator
from django.views.generic import DetailView
# اینو بعدا چک کنم

# Create your views here.

@staff_member_required
def dashboard(request):
    now = timezone.now()
    last_30_days = now - timedelta(days=30)

    profiles = CRMProfile.objects.select_related('customer').all()

    context={
        'total_customers': Customer.objects.count(),
        'new_customers': Customer.objects.filter(
            user__date_joined__gte=last_30_days
        ).count(),
        'vip_customers':CRMProfile.objects.filter(is_vip=True).count(),
        'total_sales': CRMProfile.objects.aggregate(
            total=Sum('lifetime_value')
        )['total'] or 0,
        'top_customers': CRMProfile.objects.order_by(
            '-lifetime_value'
        ).select_related('customer__user')[:5],
        'profiles': profiles,
    }
    return render(request,'crm/dashboard.html',context)


def customer_list(request):
    search_query = request.GET.get('q','')
    tag_filter = request.GET.get('tags','')
    vip_filter = request.GET.get('is_vip','')
    min_ltv = request.GET.get('min_ltv')
    max_ltv = request.GET.get('max_ltv')
    acquisition_source = request.GET.get('manba')

    profiles = CRMProfile.objects.select_related('customer').all()
    tags = CustomerTag.objects.all()

    if search_query:
        profiles = profiles.filter(
            Q(customer__user__first_name__icontains=search_query)|
            Q(customer__user__last_name__icontains=search_query)|
            Q(customer__phone__icontains=search_query)
        )


    # فیلتر VIP
    is_vip = request.GET.get('is_vip')
    if is_vip in ['true', 'false']:
        profiles = profiles.filter(is_vip=(is_vip == 'true'))

    # فیلتر منبع جذب
    if acquisition_source :
        profiles = profiles.filter(acquisition_source__icontains=acquisition_source)

    # فیلتر بازه lifetime_value
    if min_ltv:
        profiles = profiles.filter(lifetime_value__gte=min_ltv)
    if max_ltv:
        profiles = profiles.filter(lifetime_value__lte=max_ltv)
        profiles = profiles.order_by('-lifetime_value')


    # فیلتر تگ
    if tag_filter:
        profiles = profiles.filter(tags__name=tag_filter)

    paginator = Paginator(profiles,20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context={
        'page_obj': page_obj,
        'search_query': search_query,
        'tag_filter': tag_filter,
        'vip_filter': vip_filter,
        'is_vip': is_vip,
        'profiles': profiles,
        'tags': tags,
        'selected_tag': tag_filter,
        'min_ltv': min_ltv,
        'max_ltv': max_ltv,
    }
    return render(request,'crm/customer_list.html',context)

class CustomerDetailView(DetailView):
    model = CRMProfile
    template_name = 'crm/customer_detail.html'
    context_object_name = 'profile'



















