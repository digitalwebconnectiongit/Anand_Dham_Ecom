from django.shortcuts import render
from .models import AanandDhamCategory, AanandDhamProduct, AnandDham_videos_gallary, HomeSlider,AnandDham_image_gallary
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import user_registration
from django.db.models import Q
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .models import user_registration
from django.http import HttpResponse, JsonResponse
from .models import Cart, AanandDhamProduct, user_registration
from django.views.decorators.http import require_POST
from django.shortcuts import render, get_object_or_404, redirect
from .models import AanandDhamProduct, user_registration, UserAddress,AanandDhamTeamMembers,AanandDhamCertificates
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Count
from .decorators import user_login_required
from django.db.models import Sum


# Create your views here.     
 
def user_base(request):
    return render(request, 'user_temp/user_base.html')



def aanand_dham_team(request):
    all_certificates = AanandDhamCertificates.objects.all()
    team_members = AanandDhamTeamMembers.objects.all()
    contaxt = {'team_members': team_members , 'all_certificates': all_certificates}
    return render(request, 'user_temp/aanand_dham_team.html' , contaxt)


def aananddham_Contact_us(request):
    return render (request, 'user_temp/contact_us.html')



def aananddham_About_us(request):
    return render(request, 'user_temp/about_us.html')



def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = user_registration.objects.get(user_email=email)
            if check_password(password, user.user_password):
                # Store user ID in session (or other auth method)
                request.session['user_id'] = user.id
                messages.success(request, f"Welcome, {user.full_name}")
                return redirect('user_profile')
            else:
                messages.error(request, "Invalid password.")
        except user_registration.DoesNotExist:
            messages.error(request, "User with this email does not exist.")
    return render(request, 'user_temp/user_login.html')



def user_logout(request):
    request.session.flush()
    messages.success(request, "Logged out successfully.")
    return redirect('user_login')


def register_user(request):
    if request.method == 'POST':
        full_name = request.POST.get('fullName')
        email = request.POST.get('email')
        phone = request.POST.get('user_phone')
        password = request.POST.get('password')
        # Check if email or phone already exists
        if user_registration.objects.filter(Q(user_email=email) | Q(user_phone=phone)).exists():
            messages.error(request, "Email or phone number already exists.")
            return render(request, 'user_temp/user_registration.html')
        # Create new user
        new_user = user_registration(
            full_name=full_name,
            user_email=email,
            user_phone=phone,
            user_password=make_password(password)
        )
        new_user.save()
        messages.success(request, "User successfully registered. Please login.")
        return redirect('user_login')
    return render(request, 'user_temp/user_registration.html')



@user_login_required
def user_profile(request):
    user = user_registration.objects.get(id=request.session['user_id'])

    # Total cart items count
    cart_count = Cart.objects.filter(user=user).aggregate(total=Sum('quantity'))['total'] or 0

    # Fetch addresses for the user
    addresses = UserAddress.objects.filter(user=user)

    return render(
        request,
        'user_temp/user_profile.html',
        {
            'user': user,
            'cart_count': cart_count,
            'addresses': addresses,
        }
    )

def index(request):
    all_certificates = AanandDhamCertificates.objects.all()
    sliders = HomeSlider.objects.all()
    aanand_dham_images = AnandDham_image_gallary.objects.all()
    # Fetch Khakara products.....
    try:
        khakara_category = AanandDhamCategory.objects.get(name__iexact="Khakara")
        khakara_products = AanandDhamProduct.objects.filter(category=khakara_category).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        khakara_products = []

    # Fetch Pottery products.....
    try:
        pottery_category = AanandDhamCategory.objects.get(name__iexact="Pottery")
        pottery_products = AanandDhamProduct.objects.filter(category=pottery_category).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        pottery_products = []
        
    # Fetch Pottery products.....
    try:
        vegetables_category = AanandDhamCategory.objects.get(name__iexact="Vegetables")
        vegetables_products = AanandDhamProduct.objects.filter(category=vegetables_category).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        vegetables_products = []
        
    # Fetch Others products
    try:
       other_category = AanandDhamCategory.objects.get(name__iexact="Others")
       other_products = AanandDhamProduct.objects.filter(category=other_category).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
       other_products = []
       
    context = {
        'sliders': sliders,
        'aanand_dham_images': aanand_dham_images,
        'khakara_products': khakara_products,
        'pottery_products': pottery_products,
        'vegetables_products':vegetables_products,
        'other_products':other_products,
        'all_certificates': all_certificates,
    }
    return render(request, 'user_temp/index.html', context)


# Products Types ....
def KhakaraProducts(request):
    all_imagse = AnandDham_image_gallary.objects.all() 
    all_products = AanandDhamProduct.objects.exclude(category__name='Khakara').order_by('?')[:20]

    try: 
        all_khakara_category = AanandDhamCategory.objects.get(name__iexact="Khakara")
        all_khakara_products = AanandDhamProduct.objects.filter(category=all_khakara_category).order_by('?')
    except AanandDhamCategory.DoesNotExist:
        all_khakara_products = []

    try:
        khakhra_category = AanandDhamCategory.objects.get(name__iexact="Khakara")
        products = AanandDhamProduct.objects.filter(category=khakhra_category, typeofproduct='best_seller').order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        products = []

    user_cart_product_ids = []
    if request.session.get('user_id'):
        user_id = request.session['user_id']
        try:
            user = user_registration.objects.get(id=user_id)
            user_cart_product_ids = Cart.objects.filter(user=user).values_list('product_id', flat=True)
        except user_registration.DoesNotExist:
            pass

    context = {
        'products': products,
        'all_khakara_products': all_khakara_products,
        'all_imagse': all_imagse,
        'all_products': all_products,
        'user_cart_product_ids': list(user_cart_product_ids),
    }

    return render(request, 'user_temp/khakara_product.html', context)


def PotteryProducts(request):
    all_imagse =  AnandDham_image_gallary.objects.all() 
    # all_products = AanandDhamProduct.objects.all().order_by('?')[:20]
    all_products = AanandDhamProduct.objects.exclude(category__name='Pottery').order_by('?')[:20]
    # All Pottery Products (random order)
    try:
        all_pottery_category = AanandDhamCategory.objects.get(name__iexact="Pottery")
        all_pottery_productd = AanandDhamProduct.objects.filter(category=all_pottery_category).order_by('?')
    except AanandDhamCategory.DoesNotExist:
        all_pottery_productd = []

    # Best Seller Pottery Products (limit 8)
    try:
        pottery_category = AanandDhamCategory.objects.get(name__iexact="Pottery")
        pottery_products = AanandDhamProduct.objects.filter(
            category=pottery_category,
            typeofproduct='best_seller'
        ).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        pottery_products = []

    # Random 5 pottery products for image display
    try:
        display_images = AanandDhamProduct.objects.filter(category=all_pottery_category).order_by('?')[:5]
    except:
        display_images = []

    user_cart_product_ids = []
    if request.session.get('user_id'):
        try:
            user = user_registration.objects.get(id=request.session['user_id'])
            user_cart_product_ids = list(
                Cart.objects.filter(user=user).values_list('product_id', flat=True)
            )
        except user_registration.DoesNotExist:
            pass


    context = {
        'pottery_products': pottery_products,
        'all_pottery_productd': all_pottery_productd,
        'display_images': display_images,
        'all_imagse':all_imagse,
        'all_products':all_products,
        'user_cart_product_ids': user_cart_product_ids,
    }

    return render(request, 'user_temp/pottery_product.html', context)


def VegetablesProducts(request):
    all_products = AanandDhamProduct.objects.exclude(category__name='Vegetables').order_by('?')[:20]

    try:
        all_vegetable_category = AanandDhamCategory.objects.get(name__iexact="Vegetables")
        all_vegetable_productd = AanandDhamProduct.objects.filter(category=all_vegetable_category).order_by('?')
    except AanandDhamCategory.DoesNotExist:
        all_vegetable_productd = []

    try:
        vegetable_category = AanandDhamCategory.objects.get(name__iexact="Vegetables")
        vegetable_products = AanandDhamProduct.objects.filter(
            category=vegetable_category,
            typeofproduct='best_seller'
        ).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        vegetable_products = []

    user_cart_product_ids = []
    if request.session.get('user_id'):
        try:
            user = user_registration.objects.get(id=request.session['user_id'])
            user_cart_product_ids = list(
                Cart.objects.filter(user=user).values_list('product_id', flat=True)
            )
        except user_registration.DoesNotExist:
            pass

    context = {
        'vegetable_products': vegetable_products,
        'all_vegetable_productd': all_vegetable_productd,
        'all_products': all_products,
        'user_cart_product_ids': user_cart_product_ids,
    }
    return render(request, 'user_temp/vegetable_product.html', context)




def OtherProduct(request):
     # Best Seller vegetable Products (limit 8)
    try:
        other_category = AanandDhamCategory.objects.get(name__iexact="Others")
        other_products = AanandDhamProduct.objects.filter(
            category=other_category,
            typeofproduct='best_seller'
        ).order_by('?')[:8]
    except AanandDhamCategory.DoesNotExist:
        other_products = []
        
    contax = {'other_products' :other_products}
        
    return render(request, 'user_temp/other_product.html' , contax)



def MainProduct(request):
    all_imagse =  AnandDham_image_gallary.objects.all().order_by('?')
    all_videos = AnandDham_videos_gallary.objects.all().order_by('?')[:1]
    all_Mainproducts  = AanandDhamProduct.objects.all().order_by('?')[:40]
    
    # Best Seller vegetable Products (limit 8)
    try:
        vegetable_products = AanandDhamProduct.objects.filter(
            typeofproduct='best_seller'
        ).order_by('?')
    except AanandDhamCategory.DoesNotExist:
        vegetable_products = []

    user_cart_product_ids = []
    if request.session.get('user_id'):
        try:
            user = user_registration.objects.get(id=request.session['user_id'])
            user_cart_product_ids = list(
                Cart.objects.filter(user=user).values_list('product_id', flat=True)
            )
        except user_registration.DoesNotExist:
            pass   
    contax = {"vegetable_products":vegetable_products,
              'all_imagse':all_imagse , 
              'all_Mainproducts':all_Mainproducts,
              'all_videos':all_videos,
             'user_cart_product_ids': user_cart_product_ids}
    
    return render(request, 'user_temp/main_product.html' , contax)



def ProductDetail(request, slug):
    product = AanandDhamProduct.objects.get(slug=slug)
    user_id = request.session.get('user_id')

    product_in_cart = False
    cart_quantity = 1  # default

    if user_id:
        user = user_registration.objects.filter(id=user_id).first()
        cart_item = Cart.objects.filter(user=user, product=product).first()
        if cart_item:
            product_in_cart = True
            cart_quantity = cart_item.quantity

    context = {
        'product': product,
        'product_in_cart': product_in_cart,
        'cart_quantity': cart_quantity
    }
    return render(request, 'user_temp/product_details.html', context)



def UserCarts(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('user_login')

    cart_items = Cart.objects.filter(user_id=user_id).select_related('product')
    total_price = sum(item.product.product_min_price * item.quantity for item in cart_items)
    total_quantity = sum(item.quantity for item in cart_items)

    return render(request, 'user_temp/user_carts.html', {
        'cart_items': cart_items,
        'total_price': total_price,
        'total_quantity': total_quantity
    })


@require_POST
def update_cart_quantity(request):
    cart_id = request.POST.get('cart_id')
    quantity = request.POST.get('quantity')
    try:
        cart_item = Cart.objects.get(id=cart_id)
        cart_item.quantity = int(quantity)
        cart_item.save()
        return JsonResponse({'success': True})
    except Cart.DoesNotExist:
        return JsonResponse({'success': False}, status=404)


@require_POST
def delete_cart_item(request):  # ✅ updated view name
    cart_id = request.POST.get('cart_id')
    user_id = request.session.get('user_id')
    try:
        cart_item = Cart.objects.get(id=cart_id, user_id=user_id)
        cart_item.delete()
        return JsonResponse({'success': True})
    except Cart.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Item not found'}, status=404)



def add_to_cart(request):
    if request.method == 'POST':
        if not request.session.get('user_id'):
            return JsonResponse({'status': 'not_logged_in'})
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 1))  # 🔥 get quantity from form
        user_id = request.session['user_id']
        try:
            user = user_registration.objects.get(id=user_id)
            product = AanandDhamProduct.objects.get(id=product_id)
        except (user_registration.DoesNotExist, AanandDhamProduct.DoesNotExist):
            return JsonResponse({'status': 'error', 'message': 'Invalid product or user'})
        cart_item, created = Cart.objects.get_or_create(user=user, product=product)
        cart_item.quantity = quantity
        cart_item.save()
        return JsonResponse({'status': 'added'})


@require_POST
def remove_from_cart(request):
    if not request.session.get('user_id'):
        return JsonResponse({'status': 'not_logged_in'})
    product_id = request.POST.get('product_id')
    user_id = request.session['user_id']
    try:
        user = user_registration.objects.get(id=user_id)
        product = AanandDhamProduct.objects.get(id=product_id)
        Cart.objects.filter(user=user, product=product).delete()
        return JsonResponse({'status': 'removed'})
    except (user_registration.DoesNotExist, AanandDhamProduct.DoesNotExist):
        return JsonResponse({'status': 'error', 'message': 'Invalid product or user'})


def Checkout_Address(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = user_registration.objects.filter(id=user_id).first()
    if not user:
        return redirect('login')
    # Handle POST request — set session data
    if request.method == "POST":
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 1))
        request.session['checkout_product_id'] = product_id
        request.session['checkout_quantity'] = quantity
    else:
        # GET request — load from session
        product_id = request.session.get('checkout_product_id')
        quantity = request.session.get('checkout_quantity', 1)

        if not product_id:
            return HttpResponse("No product selected. Please go back and try again.")
    product = AanandDhamProduct.objects.filter(id=product_id).first()
    if not product:
        return HttpResponse("Product not found.")
    addresses = UserAddress.objects.filter(user=user)
    total_price = float(product.product_min_price) * int(quantity)
    total_min_price = float(product.product_min_price) * quantity
    total_max_price = float(product.product_max_price) * quantity
    context = {
        'user': user,
        'product': product,
        'quantity': quantity,
        'total_price': total_min_price,
        'total_max_price': total_max_price,  # ✅ MAKE SURE this is included
        'addresses': addresses,
    }
    return render(request, 'user_temp/checkout_address.html', context)



def PaymentPage(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = user_registration.objects.filter(id=user_id).first()
    if not user:
        return redirect('login')
    product_id = request.session.get('checkout_product_id')
    quantity = request.session.get('checkout_quantity', 1)
    if not product_id:
        return HttpResponse("No product selected. Please go back and try again.")
    product = AanandDhamProduct.objects.filter(id=product_id).first()
    if not product:
        return HttpResponse("Product not found.")
    addresses = UserAddress.objects.filter(user=user)
    address = addresses.first() if addresses.exists() else None
    platform_fee = 20
    delivery_fee = 40
    coupon_discount = 0  # You can update this if you implement coupon 
    total_min_price = float(product.product_min_price) * int(quantity)
    total_max_price = float(product.product_max_price) * int(quantity)
    total_quantity = int(quantity)
    total_discount = total_max_price - total_min_price
    final_amount = total_min_price + platform_fee + delivery_fee - coupon_discount
    context = {
        'user': user,
        'product': product,
        'quantity': quantity,
        'total_quantity': total_quantity,
        'total_min_price': total_min_price,
        'total_max_price': total_max_price,
        'total_discount': total_discount,
        'platform_fee': platform_fee,
        'delivery_fee': delivery_fee,
        'coupon_discount': coupon_discount,
        'final_amount': final_amount,
        'address': address,
    }
    return render(request, 'user_temp/payments_page.html', context)



@csrf_exempt
def place_order(request):
    if request.method == 'POST':
        try:
            user_id = request.session.get('user_id')
            user = user_registration.objects.get(id=user_id)
            product_id = request.session.get('checkout_product_id')
            quantity = int(request.session.get('checkout_quantity', 1))
            product = AanandDhamProduct.objects.get(id=product_id)
            address = UserAddress.objects.filter(user=user).first()

            # Check if enough quantity is available
            if product.product_quantity < quantity:
                return JsonResponse({'success': False, 'message': 'Not enough stock available.'})

            data = json.loads(request.body)
            payment_method = data.get('payment_method', 'COD')

            platform_fee = 20
            delivery_fee = 40
            total_min_price = float(product.product_min_price) * quantity
            final_amount = total_min_price + platform_fee + delivery_fee

            # Create the order
            order = Order.objects.create(
                user=user,
                product=product,
                quantity=quantity,
                total_amount=final_amount,
                payment_method=payment_method,
                payment_status='PAID' if payment_method != 'COD' else 'PENDING',
                address=address,
                city=user.user_city,
                state=user.user_state,
                country=user.user_country,
                pincode=user.user_pincode,
                created_at=timezone.now()
            )

            # Decrease the product quantity
            product.product_quantity -= quantity
            product.save(update_fields=['product_quantity'])

            message = f"Your order #{order.pk} for '{product.product_name}' with {payment_method} at '{address.address}' is placed."
            return JsonResponse({
                'success': True,
                'message': message,
                'redirect_url': '/user_orders/'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    return JsonResponse({'success': False, 'message': 'Invalid request'})


def user_orders(request): 
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = user_registration.objects.get(id=user_id)
    orders = Order.objects.filter(user=user).order_by('-created_at')
    return render(request, 'user_temp/user_orders.html', {'orders': orders})



@csrf_exempt
def update_order_status(request):
    if request.method == "POST":
        order_id = request.POST.get("order_id")
        field = request.POST.get("field")
        value = request.POST.get("value")

        try:
            order = Order.objects.get(pk=order_id)
            if field in ['payment_method', 'payment_status', 'order_status']:
                setattr(order, field, value)
                order.save()
                return JsonResponse({"status": "success"})
        except Order.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Order not found"})

    return JsonResponse({"status": "error", "message": "Invalid request"})




def user_order_status_view(request, order_id):
    order = get_object_or_404(Order, pk=order_id)

    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        payment_status = request.POST.get('payment_status')
        order_status = request.POST.get('order_status')

        # Update order fields if posted
        if payment_method in dict(Order.PAYMENT_METHOD_CHOICES).keys():
            order.payment_method = payment_method
        if payment_status in dict(Order.PAYMENT_STATUS_CHOICES).keys():
            order.payment_status = payment_status
        if order_status in dict(Order.ORDER_STATUS_CHOICES).keys():
            order.order_status = order_status

        order.save()
        return redirect('user_order_status', order_id=order.id)  # redirect to same page after POST

    context = {
        'order': order,
        'PAYMENT_METHOD_CHOICES': Order.PAYMENT_METHOD_CHOICES,
        'PAYMENT_STATUS_CHOICES': Order.PAYMENT_STATUS_CHOICES,
        'ORDER_STATUS_CHOICES': Order.ORDER_STATUS_CHOICES,
    }
    return render(request, 'user_temp/user_order_status.html', context)




# Aanand Dham Views Section .......... 


from django.shortcuts import render, redirect
from .models import AanandDhamProduct, AanandDhamCategory
from django.utils.text import slugify
from django.contrib import messages


def AanandDham_add_products(request):
    categories = AanandDhamCategory.objects.all()

    if request.method == 'POST':
        category_id = request.POST.get('category')
        product_name = request.POST.get('product_name')
        min_price = request.POST.get('min_price')
        max_price = request.POST.get('max_price')
        quantity = request.POST.get('quantity')
        short_desc = request.POST.get('short_description')
        long_desc = request.POST.get('long_description')

        product = AanandDhamProduct.objects.create(
            category_id=category_id,
            product_name=product_name,
            product_min_price=min_price,
            product_max_price=max_price,
            product_quantity=quantity,
            product_short_description=short_desc,
            product_long_description=long_desc,
            product_image_1=request.FILES.get('image1'),
            product_image_2=request.FILES.get('image2'),
            product_image_3=request.FILES.get('image3'),
            product_image_4=request.FILES.get('image4'),
            product_image_5=request.FILES.get('image5'),
            certification_image_1=request.FILES.get('cert_image1'),
            certification_image_2=request.FILES.get('cert_image2'),
            certification_image_3=request.FILES.get('cert_image3'),
        )

        # ✅ Add success message
        messages.success(request, f'Your product "{product_name}" was added successfully.')
        return redirect('AanandDham_add_products')

    return render(request, 'aanand_dham_dash_temp/aananddham_add_products.html', {
        'categories': categories
    })




def AanandDham_products_list(request):
    # All products
    added_products = AanandDhamProduct.objects.all().order_by('-created_at')
    # Total product count
    total_product_count = added_products.count()
    # Category-wise product count
    category_counts = AanandDhamCategory.objects.annotate(product_count=Count('products'))

    context = {
        'added_products': added_products,
        'total_product_count': total_product_count,
        'category_counts': category_counts,
    }
    return render(request, 'aanand_dham_dash_temp/aananddham_products_list.html', context)



def AanandDham_carts_list(request):
    all_carts = Cart.objects.all().order_by('-added_at')
    total_cart_count = all_carts.count()
    contax = {
        'all_carts': all_carts,
        'total_cart_count': total_cart_count,
    }
    return render(request, 'aanand_dham_dash_temp/aananddham_Carts_list.html' , contax)




def AanandDham_dashboard(request):
    added_products = AanandDhamProduct.objects.all().order_by('-created_at')
    # Dashboard metrics
    total_product_count = added_products.count()
    category_counts = AanandDhamCategory.objects.annotate(product_count=Count('products'))
    total_user_count = user_registration.objects.count()
    total_cart_count = Cart.objects.count()
    total_order_count = Order.objects.count()
    
    # Add your user form model count when available
    total_user_form_count = 0  # Replace with: YourFormModel.objects.count()
    context = {
        'added_products': added_products,
        'total_product_count': total_product_count,
        'category_counts': category_counts,
        'total_user_count': total_user_count,
        'total_cart_count': total_cart_count,
        'total_order_count': total_order_count,
        'total_user_form_count': total_user_form_count,
    }
    return render(request, 'aanand_dham_dash_temp/aananddham_dashboard.html', context)



def registration_total_user(request):
    users = user_registration.objects.all()
    user_data = []
    for user in users:
        cart_count = Cart.objects.filter(user=user).count()
        order_count = Order.objects.filter(user=user).count()
        user_data.append({
            'user': user,
            'cart_count': cart_count,
            'order_count': order_count,
        })
    context = {
        'user_data': user_data,
    }
    return render(request, 'aanand_dham_dash_temp/registration_total_user.html', context)


from django.shortcuts import render, get_object_or_404
from .models import Order, user_registration
from .models import Order

def AD_register_user_order(request, user_id):
    user = get_object_or_404(user_registration, id=user_id)
    orders = Order.objects.filter(user=user).select_related('product', 'address').order_by('-created_at')
    context = {
        'user': user,
        'orders': orders,
        'ORDER_STATUS_CHOICES': Order.ORDER_STATUS_CHOICES,
        'PAYMENT_METHOD_CHOICES': Order.PAYMENT_METHOD_CHOICES,
        'PAYMENT_STATUS_CHOICES': Order.PAYMENT_STATUS_CHOICES,
    }
    return render(request, 'aanand_dham_dash_temp/AD_register_user_orders.html', context)


@csrf_exempt
def update_order_status(request):
    if request.method == "POST":
        order_id = request.POST.get("order_id")
        field = request.POST.get("field")
        value = request.POST.get("value")
        try:
            order = Order.objects.get(pk=order_id)
            if field in ['payment_method', 'payment_status', 'order_status']:
                setattr(order, field, value)
                order.save()
                return JsonResponse({"status": "success"})
        except Order.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Order not found"})

    return JsonResponse({"status": "error", "message": "Invalid request"})
