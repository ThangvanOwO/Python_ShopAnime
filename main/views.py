"""
=============================================================================
                        VIEW - Xử lý logic nghiệp vụ
=============================================================================
Mô hình MVT của Django:
    M - Model:    Định nghĩa cấu trúc bảng trong database (models.py)
    V - View:     Xử lý logic, lấy dữ liệu (file này)
    T - Template: Hiển thị giao diện HTML (templates/)

Luồng hoạt động:
    1. User truy cập URL (urls.py)
    2. URL gọi View tương ứng (views.py) 
    3. View lấy dữ liệu từ Model (models.py)
    4. View trả về Template với dữ liệu (templates/)
=============================================================================
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import Category, Product, ClientUser, Order, OrderDetail, Post


# =============================================================================
# TRANG CHỦ
# =============================================================================
def home_page(request):
    """
    Trang chủ - Hiển thị sản phẩm nổi bật và bài viết mới
    URL: /
    Template: main/home.html
    """
    # Lấy dữ liệu từ Model
    posts = Post.objects.all().order_by('-created_at')[:5]  # 5 bài viết mới nhất
    trending_products = Product.objects.all().order_by('-id')[:4]  # 4 sản phẩm mới nhất
    categories = Category.objects.all()                      # Tất cả danh mục

    # Đóng gói dữ liệu gửi sang Template
    context = {
        'posts': posts,
        'trending_products': trending_products,
        'categories': categories,
        'title': 'Trang chủ AnimeShop',
    }
    
    # Trả về Template với dữ liệu
    return render(request, 'main/home.html', context)


# =============================================================================
# TRANG DANH MỤC SẢN PHẨM
# =============================================================================
def category_page(request):
    """
    Trang danh mục - Hiển thị sản phẩm theo danh mục
    URL: /category/?category=Figure
    Template: main/category.html
    """
    # Lấy tất cả danh mục
    categories = Category.objects.all()
    
    # Lấy tên danh mục từ URL (?category=Figure)
    category_name = request.GET.get('category')
    
    if category_name:
        # Nếu có chọn danh mục -> Lọc sản phẩm theo danh mục
        selected_category = Category.objects.filter(name__iexact=category_name).first()
        if selected_category:
            products = Product.objects.filter(category_id=selected_category.id)
        else:
            products = Product.objects.none()
    else:
        # Không chọn danh mục -> Hiển thị tất cả
        products = Product.objects.all()
        selected_category = None

    context = {
        'categories': categories,
        'products': products,
        'selected_category': selected_category,
        'title': 'Danh mục sản phẩm'
    }
    return render(request, 'main/category.html', context)


# =============================================================================
# TRANG TÌM KIẾM
# =============================================================================
def search_page(request):
    """
    Trang tìm kiếm - Tìm sản phẩm theo tên
    URL: /search/?q=miku
    Template: main/search.html
    """
    # Lấy từ khóa tìm kiếm từ URL (?q=miku)
    query = request.GET.get('q', '')
    
    # Tìm sản phẩm có tên chứa từ khóa
    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = []
    
    context = {
        'products': products,
        'query': query,
        'title': f'Tìm kiếm: {query}'
    }
    return render(request, 'main/search.html', context)


# =============================================================================
# TRANG CHI TIẾT SẢN PHẨM
# =============================================================================
def product_page(request, pk):
    """
    Trang chi tiết sản phẩm
    URL: /product/5/
    Template: main/product.html
    """
    # Lấy sản phẩm theo ID, nếu không có trả về 404
    product = get_object_or_404(Product, pk=pk)
    
    # Tăng lượt xem
    product.view += 1
    product.save()
    
    # Lấy sản phẩm liên quan (cùng danh mục)
    related_products = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
        'title': product.name
    }
    return render(request, 'main/product.html', context)


# =============================================================================
# GIỎ HÀNG
# =============================================================================
def cart_page(request):
    """
    Trang giỏ hàng - Hiển thị sản phẩm đã thêm vào giỏ
    URL: /cart/
    Template: main/cart.html
    """
    # Lấy giỏ hàng từ session (lưu tạm trên trình duyệt)
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    # Duyệt qua từng sản phẩm trong giỏ
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(pk=product_id)
            item_total = product.price * quantity if product.price else 0
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })
            total += item_total
        except Product.DoesNotExist:
            pass
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'title': 'Giỏ hàng'
    }
    return render(request, 'main/cart.html', context)


def add_to_cart(request, pk):
    """Thêm sản phẩm vào giỏ hàng"""
    cart = request.session.get('cart', {})
    product_id = str(pk)
    
    # Lấy tên sản phẩm để hiển thị trong thông báo
    try:
        product = Product.objects.get(pk=pk)
        product_name = product.name
    except Product.DoesNotExist:
        product_name = "Sản phẩm"
    
    # Nếu đã có trong giỏ -> tăng số lượng, chưa có -> thêm mới
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1
    
    request.session['cart'] = cart
    
    # Hiển thị thông báo thành công
    messages.success(request, f'Đã thêm "{product_name}" vào giỏ hàng!')
    
    # Quay lại trang trước đó (không chuyển sang cart)
    referer = request.META.get('HTTP_REFERER')
    if referer:
        return redirect(referer)
    return redirect('category')


def remove_from_cart(request, pk):
    """Xóa sản phẩm khỏi giỏ hàng"""
    cart = request.session.get('cart', {})
    product_id = str(pk)
    
    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
    
    return redirect('cart')


def update_cart_quantity(request, product_id):
    """Cập nhật số lượng sản phẩm trong giỏ"""
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        product_id_str = str(product_id)
        action = request.POST.get('action')
        
        if product_id_str in cart:
            if action == 'increase':
                cart[product_id_str] += 1
            elif action == 'decrease':
                cart[product_id_str] -= 1
                if cart[product_id_str] <= 0:
                    del cart[product_id_str]
        
        request.session['cart'] = cart
    
    return redirect('cart')


# =============================================================================
# THANH TOÁN
# =============================================================================
def checkout_page(request):
    """
    Trang thanh toán
    URL: /checkout/
    Template: main/checkout.html
    """
    cart = request.session.get('cart', {})
    
    if not cart:
        return redirect('cart')
    
    # Lấy thông tin sản phẩm trong giỏ hàng
    cart_items = []
    total = 0
    
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(pk=product_id)
            item_total = product.price * quantity if product.price else 0
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })
            total += item_total
        except Product.DoesNotExist:
            pass
    
    # Phí ship
    shipping_fee = 30000 if cart_items else 0
    final_total = total + shipping_fee
    
    context = {
        'title': 'Thanh toán',
        'cart_items': cart_items,
        'total': total,
        'shipping_fee': shipping_fee,
        'final_total': final_total
    }
    return render(request, 'main/checkout.html', context)


# =============================================================================
# ĐĂNG KÝ / ĐĂNG NHẬP / ĐĂNG XUẤT
# =============================================================================
def register_page(request):
    """
    Trang đăng ký tài khoản
    URL: /register/
    Template: main/register.html
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if email and password:
            # Tạo user mới trong database
            user = ClientUser.objects.create(email=email, password=password, role='user')
            return redirect('login')
    
    context = {'title': 'Đăng ký'}
    return render(request, 'main/register.html', context)


def login_page(request):
    """
    Trang đăng nhập
    URL: /login/
    Template: main/login.html
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            # Kiểm tra email và password trong database
            user = ClientUser.objects.get(email=email, password=password)
            
            # Lưu thông tin user vào session
            request.session['user_id'] = user.id
            request.session['user_email'] = user.email
            return redirect('home')
            
        except ClientUser.DoesNotExist:
            context = {
                'error': 'Email hoặc mật khẩu không đúng',
                'title': 'Đăng nhập'
            }
            return render(request, 'main/login.html', context)
    
    context = {'title': 'Đăng nhập'}
    return render(request, 'main/login.html', context)


def logout_view(request):
    """Đăng xuất - Xóa session"""
    request.session.flush()
    return redirect('home')


# =============================================================================
# TRANG GIỚI THIỆU
# =============================================================================
def about_page(request):
    """
    Trang giới thiệu
    URL: /about/
    Template: main/about.html
    """
    context = {
        'title': 'Giới thiệu',
        'description': 'Website bán đồ Anime - Được xây dựng bằng Django'
    }
    return render(request, 'main/about.html', context)
    
    return redirect('cart')
