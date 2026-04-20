from django.db import models
from django.db import models
from django.utils import timezone
from django.utils.text import slugify
# Create your models here.


class user_registration(models.Model):
    USER_GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other')
    ]
    USER_TYPE = [
        ('User', 'User'),
        ('Aanand_Dham', 'Aanand_Dham'),
        ('Other', 'Other')
    ]
    USER_GENDER = [
        ('Male','Male'),
        ('Female','Female'),
        ('Other','Other')
    ]
    usertype = models.CharField(max_length=20, choices=USER_TYPE, default='User')
    user_profile_img = models.ImageField(upload_to='user_profile_images',null=True, blank=True)
    full_name = models.CharField(max_length=100)
    user_email = models.EmailField(max_length=100)
    user_phone = models.BigIntegerField(null=True, blank=True)
    user_password = models.CharField(max_length=128) 
    user_phone_alt = models.BigIntegerField(null=True, blank=True)
    user_bod = models.DateField(null=True, blank=True)
    user_gender = models.CharField(max_length=10, choices=USER_GENDER, default='Male')
    typeofgender = models.CharField(max_length=20, choices=USER_GENDER_CHOICES, default='Male', null=True, blank=True)
    user_city = models.CharField(max_length=50, null=True, blank=True)
    user_state = models.CharField(max_length=100, null=True, blank=True)
    user_country = models.CharField(max_length=100, null=True, blank=True)
    user_pincode = models.CharField(max_length=6 ,  null=True, blank=True)

    user_created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.full_name


# ➕ New model for multiple landmarks and addresses

class UserAddress(models.Model):
    user = models.ForeignKey(user_registration, related_name='addresses', on_delete=models.CASCADE)
    landmark = models.CharField(max_length=500, null=True, blank=True)
    address = models.CharField(max_length=500,null=True, blank=True)

    def __str__(self):
        return f"{self.landmark} - {self.address}"


class HomeSlider(models.Model):
    name = models.CharField(max_length=255)
    coupon_code = models.CharField(max_length=15)
    image = models.ImageField(upload_to='home_sliders/')
    created_at = models.DateTimeField(default=timezone.now)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class AnandDham_image_gallary(models.Model):
    img_name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='anand_dham_image_gallary')
    img_description = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.img_name


class AnandDham_videos_gallary(models.Model):
    img_name = models.CharField(max_length=100)
    video_file = models.FileField(upload_to='videos/')
    img_description = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.img_name
    

   
# Models Product Section .... 
from django.utils.text import slugify

class AanandDhamCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='aanand_dham/categories/', blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name


class AanandDhamProduct(models.Model):
    PRODUCT_TYPE_CHOICES = [
        ('best_seller', 'Best Seller'), 
        ('normal', 'Normal'),
    ]
    category = models.ForeignKey('AanandDhamCategory', on_delete=models.CASCADE, related_name='products')
    product_name = models.CharField(max_length=200)
    
    product_image_1 = models.ImageField(upload_to='aanand_dham/products/', verbose_name="Main Image")
    product_image_2 = models.ImageField(upload_to='aanand_dham/products/', verbose_name="Second Image")
    product_image_3 = models.ImageField(upload_to='aanand_dham/products/', blank=True, null=True)
    product_image_4 = models.ImageField(upload_to='aanand_dham/products/', blank=True, null=True)
    product_image_5 = models.ImageField(upload_to='aanand_dham/products/', blank=True, null=True)
    
    product_min_price = models.DecimalField(max_digits=10, decimal_places=2)
    product_max_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    product_short_description = models.CharField(max_length=255)
    product_long_description = models.TextField()
    
    certification_image_1 = models.ImageField(upload_to='aanand_dham/certifications/', blank=True, null=True)
    certification_image_2 = models.ImageField(upload_to='aanand_dham/certifications/', blank=True, null=True)
    certification_image_3 = models.ImageField(upload_to='aanand_dham/certifications/', blank=True, null=True)
    product_quantity = models.PositiveIntegerField()
    typeofproduct = models.CharField(
        max_length=20,
        choices=PRODUCT_TYPE_CHOICES,
        default='normal'
    )
    created_at = models.DateTimeField(default=timezone.now)
    slug = models.SlugField(unique=True, blank=True, null=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)  
        if not self.slug:
            base_slug = slugify(f"{self.product_name}-{self.id}-{self.category.name}")
            self.slug = base_slug
            super().save(update_fields=['slug'])

    def __str__(self):
        return self.product_name


class Cart(models.Model):
    user = models.ForeignKey(user_registration, on_delete=models.CASCADE)
    product = models.ForeignKey(AanandDhamProduct, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('user', 'product')  # Prevent duplicate entries

    def __str__(self):
        return f"{self.user.full_name} - {self.product.product_name} - {self.quantity}"

class CouponCode(models.Model):
    category = models.ForeignKey('AanandDhamCategory', on_delete=models.CASCADE)
    price_off = models.IntegerField(max_length=10)
    coupon_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(default=timezone.now)
    end_date = models.DateField()

    def __str__(self):
        return f"{self.category} - {self.coupon_name} - {self.price_off}"

    
class Order(models.Model):
    ORDER_STATUS_CHOICES = [
    ('PLACED', 'Order Placed'),
    ('SHIPPING', 'Order Shipping'),
    ('DELIVERING', 'Delivered Today'),
    ('DELIVERED', 'Order Delivered'),
]

    PAYMENT_METHOD_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('UPI', 'UPI'),
        ('CARD', 'Card'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
        ('FAILED', 'Failed'),
    ]

    user = models.ForeignKey('user_registration', on_delete=models.CASCADE)
    product = models.ForeignKey('AanandDhamProduct', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHOD_CHOICES, default='COD')
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default='PENDING')
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    country = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=10, null=True, blank=True)
    address = models.ForeignKey('UserAddress', on_delete=models.SET_NULL, null=True)
    order_status = models.CharField(max_length=20, choices=ORDER_STATUS_CHOICES, default='PLACED')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Order #{self.pk} - {self.user.full_name}"


class AanandDhamTeamMembers(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='aanand_dham/team/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name
    
    
class AanandDhamCertificates(models.Model):
    certificate_name = models.CharField(max_length=100)
    certificate_image = models.ImageField(upload_to='aanand_dham/certificates/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.certificate_name