from django.urls import path
from App.views import AanandDham_dashboard
from . import views

urlpatterns = [ 
    
    path('user_base', views.user_base, name='user_base'),
    path('aanand_dham_team', views.aanand_dham_team, name='aanand_dham_team'),
    path('user_login', views.user_login, name='user_login'),
    path('user_registration', views.register_user, name='user_registration'),
    path('user_logout', views.user_logout, name='user_logout'),
    path('aananddham_Contact_us', views.aananddham_Contact_us, name='aananddham_Contact_us'),
    path('aananddham_About_us', views.aananddham_About_us, name='aananddham_About_us'),
    path('user_profile', views.user_profile , name='user_profile'),
   
    path('', views.index , name='index'),
    path('KhakaraProducts', views.KhakaraProducts, name='KhakaraProducts'),
    path('PotteryProducts', views.PotteryProducts, name='PotteryProducts'),
    path('VegetablesProducts', views.VegetablesProducts, name='VegetablesProducts'),
    path('OtherProduct', views.OtherProduct, name='OtherProduct'),
    path('MainProduct', views.MainProduct, name='MainProduct'),
    path('MainProduct', views.MainProduct, name='MainProduct'),

    path('ProductDetail/<slug:slug>/', views.ProductDetail, name='ProductDetail'),

  path('UserCarts/', views.UserCarts, name='UserCarts'),
    path('update-cart-quantity/', views.update_cart_quantity, name='update_cart_quantity'),
    path('delete-cart-item/', views.delete_cart_item, name='delete_cart_item'), 


    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/', views.remove_from_cart, name='remove_from_cart'),
   

   path('Checkout_Address', views.Checkout_Address, name='Checkout_Address'),
   path('PaymentPage', views.PaymentPage, name='PaymentPage'),
   path('place-order/', views.place_order, name='place_order'),
    path('user_orders/', views.user_orders, name='user_orders'),
    path('user_order_status/<int:order_id>/', views.user_order_status_view, name='user_order_status'),









# AanandDham Page Urls ...... 
   path('AanandDham_dashboard', views.AanandDham_dashboard, name='AanandDham_dashboard'),
   path('AanandDham_add_products', views.AanandDham_add_products, name='AanandDham_add_products'),
   
   
   
   
   path('AanandDham_products_list', views.AanandDham_products_list, name='AanandDham_products_list'),
   path('AanandDham_carts_list', views.AanandDham_carts_list, name='AanandDham_carts_list'),
   path('registration_total_user/', views.registration_total_user, name='registration_total_user'),
   path('AD_register_user_order/<int:user_id>/', views.AD_register_user_order, name='AD_register_user_order'),
   path('update-order-status/', views.update_order_status, name='update_order_status'),




]
