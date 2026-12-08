from django.contrib import admin
from .models import *
# Register your models here.

class CustomerNoteInline(admin.TabularInline):
    model = CustomerNote
    extra = 1 # یه فرم خالی برای یادداشت جدید
    readonly_friends = ['created_at']

@admin.register(CRMProfile)
class CRMProfileAdmin(admin.ModelAdmin):
    list_display = ['get_name','get_phone','lifetime_value_display','is_vip','last_contact']
    list_filter = ['is_vip','tags']
    search_fields = ['customer__user__first_name','customer__user__last_name','customer__phone']
    list_editable = ['is_vip']
    inlines = [CustomerNoteInline]

    def get_name(self,obj):
        return obj.customer.user.get_full_name() or obj.customer.user.username
    get_name.short_description = 'نام مشتری'

    def get_phone(selfself,obj):
        return obj.customer.user.mobile
    get_phone.short_description = 'تلفن'

    def lifetime_value_display(self,obj):
        return f"{obj.lifetime_value:,}تومان"
    lifetime_value_display.short_description = 'ارزش کل خرید'

    action =['mark_as_vip','remove_vip']

    def mark_as_vip(self,request,queryset):
        queryset.update(is_vip=True)
        self.message_user(request,'مشتریان انتخابی VIP شدند ')
    mark_as_vip.short_description = 'تبدیل به مشتری VIP'

    def remove_vip(self,request,queryset):
        queryset.update(is_vip=False)
        self.message_user(request,"وضعیت VIP حذف شد ")
    remove_vip.short_description = 'حذف وضعیت VIP'

@admin.register(CustomerTag)
class CustomerTagAdmin(admin.ModelAdmin):
    list_display = ['name']


















