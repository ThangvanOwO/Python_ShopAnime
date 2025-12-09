"""
=============================================================================
                        URL - Định tuyến đường dẫn
=============================================================================
Mô hình MVT của Django:
    M - Model:    Định nghĩa cấu trúc bảng trong database (models.py)
    V - View:     Xử lý logic, lấy dữ liệu (views.py)
    T - Template: Hiển thị giao diện HTML (templates/)

File này định nghĩa các URL và liên kết với View tương ứng
Khi user truy cập URL -> Django gọi View để xử lý
=============================================================================
"""

from django.urls import path
from . import views

urlpatterns = [
    # =========================
    # TRANG CHÍNH
    # =========================
    path('', views.home_page, name='home'),                    # Trang chủ
    path('about/', views.about_page, name='about'),            # Giới thiệu
    
    # =========================
    # SẢN PHẨM
    # =========================
    path('category/', views.category_page, name='category'),   # Danh mục sản phẩm
    path('product/<int:pk>/', views.product_page, name='product'),  # Chi tiết sản phẩm
    path('search/', views.search_page, name='search'),         # Tìm kiếm
    
    # =========================
    # GIỎ HÀNG
    # =========================
    path('cart/', views.cart_page, name='cart'),               # Xem giỏ hàng
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),  # Thêm vào giỏ
    path('remove-from-cart/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),  # Xóa khỏi giỏ
    path('update-cart-quantity/<int:product_id>/', views.update_cart_quantity, name='update_cart_quantity'),  # Cập nhật số lượng
    path('checkout/', views.checkout_page, name='checkout'),   # Thanh toán
    
    # =========================
    # TÀI KHOẢN
    # =========================
    path('register/', views.register_page, name='register'),   # Đăng ký
    path('login/', views.login_page, name='login'),            # Đăng nhập
    path('logout/', views.logout_view, name='logout'),         # Đăng xuất
]
