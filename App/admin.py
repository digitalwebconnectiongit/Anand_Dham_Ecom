from django.contrib import admin

from .models import HomeSlider,AnandDham_image_gallary,AnandDham_videos_gallary,AanandDhamCategory,AanandDhamProduct,Cart,CouponCode, Order
from .models import AanandDhamTeamMembers,AanandDhamCertificates

admin.site.register(HomeSlider)
admin.site.register(AnandDham_image_gallary)
admin.site.register(AnandDham_videos_gallary)
admin.site.register(AanandDhamCategory)
admin.site.register(Cart)
admin.site.register(CouponCode)
admin.site.register(Order)
admin.site.register(AanandDhamTeamMembers)
admin.site.register(AanandDhamCertificates)




@admin.register(AanandDhamProduct)
class AanandDhamProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'category', 'product_quantity', 'typeofproduct', 'slug')
    
    
    
from django.contrib import admin
from .models import user_registration, UserAddress


# Inline admin to add multiple addresses within user_registration in admin
class UserAddressInline(admin.TabularInline):  
    model = UserAddress
    extra = 1  


# Main admin for user_registration
@admin.register(user_registration)
class UserRegistrationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'user_email', 'usertype', 'user_phone', 'user_city', 'user_created_at')
    search_fields = ('full_name', 'user_email', 'user_city', 'user_state')
    list_filter = ('usertype', 'typeofgender', 'user_state')
    inlines = [UserAddressInline]  


# Optional: If you want to manage UserAddress separately
@admin.register(UserAddress)
class UserAddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'landmark', 'address')
    search_fields = ('landmark', 'address', 'user__full_name')

    
    











