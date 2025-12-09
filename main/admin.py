from django.contrib import admin
from django.utils.html import format_html
# Import đầy đủ 6 model
from .models import Category, Product, ClientUser, Order, OrderDetail, Post

# --- 1. CẤU HÌNH SẢN PHẨM ---
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'display_image', 'name', 'formatted_price', 'quantity', 'category')
    search_fields = ['name', 'category__name']
    list_filter = ('category',)
    list_editable = ('quantity',)

    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit:cover; border-radius:5px;" />', obj.image)
        return "No Image"
    display_image.short_description = "Ảnh"

    def formatted_price(self, obj):
        if obj.price:
            return "{:,.0f} đ".format(obj.price).replace(",", ".")
        return "0 đ"
    formatted_price.short_description = "Giá bán"

# --- 2. CẤU HÌNH BÀI VIẾT ---
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'is_published')
    list_filter = ('is_published',)

# --- 3. CẤU HÌNH ĐƠN HÀNG ---
class OrderAdmin(admin.ModelAdmin):
    list_display = ('code', 'user', 'status')
    list_filter = ('status',)

# --- 4. CẤU HÌNH CHI TIẾT ---
class OrderDetailAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantily', 'price')

# --- ĐĂNG KÝ TẤT CẢ ---
admin.site.register(Category)
admin.site.register(ClientUser)
admin.site.register(Product, ProductAdmin)
admin.site.register(Post, PostAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderDetail, OrderDetailAdmin)