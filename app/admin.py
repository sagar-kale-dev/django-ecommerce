from django.contrib import admin

from . import models

rows_per_page = 10


@admin.register(models.User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email']
    list_per_page = rows_per_page
    ordering = ['email']
    search_fields = ['^email']


@admin.register(models.Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured_product']
    list_per_page = rows_per_page
    ordering = ['title']


@admin.register(models.Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ['description', 'discount']
    list_per_page = rows_per_page


@admin.register(models.Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'unit_price']
    list_editable = ['unit_price']
    list_per_page = rows_per_page
    ordering = ['title']
    search_fields = ['title__istartswith']


@admin.register(models.Customer)
class CustomerAdmin(admin.ModelAdmin):
    search_fields = ['user__first_name', 'user__last_name']
    list_display = ['get_first_name', 'get_last_name',
                    'phone', 'birth_date', 'membership']
    list_editable = ['membership']
    list_per_page = 10
    ordering = ['user__first_name', 'user__last_name']

    @admin.display(description='First Name')
    def get_first_name(self, obj):
        return obj.user.first_name

    @admin.display(description='Last Name')
    def get_last_name(self, obj):
        return obj.user.last_name


@admin.register(models.Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['get_email', 'street', 'city']
    list_editable = []
    list_per_page = rows_per_page
    ordering = []

    @admin.display(description='Email')
    def get_email(self, obj):
        return obj.customer.user.email


class OrderItemInline(admin.TabularInline):
    autocomplete_fields = ['product']
    model = models.OrderItem
    extra = 0


@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    autocomplete_fields = ['customer']
    inlines = [OrderItemInline]
    list_display = ['id', 'placed_at', 'payment_status']
    list_per_page = rows_per_page
    ordering = ['id']


@admin.register(models.OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'get_product', 'quantity', 'unit_price']
    list_per_page = rows_per_page
    ordering = ['id']

    @admin.display(description='Product')
    def get_product(self, obj):
        return obj.product.title


@admin.register(models.Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'created_at']
    list_per_page = rows_per_page
    ordering = ['id']


@admin.register(models.CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'get_cart_id', 'get_product_title', 'quantity']
    list_per_page = rows_per_page
    ordering = ['id']

    @admin.display(description='Cart')
    def get_cart_id(self, obj):
        return obj.cart.id

    @admin.display(description='Product')
    def get_product_title(self, obj):
        return obj.product.title


@admin.register(models.Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['get_product_title', 'title', 'description', 'date']
    list_per_page = rows_per_page
    list_filter = ['product__title']
    ordering = ['title']

    @admin.display(description='Product')
    def get_product_title(self, obj):
        return obj.product.title
