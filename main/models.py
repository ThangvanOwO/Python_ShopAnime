"""
=============================================================================
                        MODEL - Định nghĩa cấu trúc dữ liệu
=============================================================================
Mô hình MVT của Django:
    M - Model:    Định nghĩa cấu trúc bảng trong database (file này)
    V - View:     Xử lý logic, lấy dữ liệu (views.py)
    T - Template: Hiển thị giao diện HTML (templates/)

File này chứa các Model - tương ứng với các bảng trong MySQL database
=============================================================================
"""

from django.db import models


# =============================================================================
# 1. CATEGORY - Bảng danh mục sản phẩm
# =============================================================================
class Category(models.Model):
    """
    Bảng: categories
    Mục đích: Lưu các danh mục sản phẩm (Figure, Manga, Cosplay...)
    """
    name = models.CharField(max_length=256, verbose_name="Tên danh mục")

    class Meta:
        managed = False          # Django không tự tạo/sửa bảng này
        db_table = 'categories'  # Tên bảng trong MySQL
        verbose_name = "Danh mục"
        verbose_name_plural = "Danh mục"
    
    def __str__(self):
        return self.name or "Không có tên"


# =============================================================================
# 2. PRODUCT - Bảng sản phẩm
# =============================================================================
class Product(models.Model):
    """
    Bảng: products
    Mục đích: Lưu thông tin sản phẩm (tên, giá, ảnh, mô tả...)
    Liên kết: Mỗi sản phẩm thuộc 1 danh mục (ForeignKey -> Category)
    """
    name = models.CharField(max_length=255, verbose_name="Tên sản phẩm")
    image = models.TextField(blank=True, null=True, verbose_name="Đường dẫn ảnh")
    description = models.TextField(blank=True, null=True, verbose_name="Mô tả")
    price = models.DecimalField(max_digits=15, decimal_places=0, verbose_name="Giá bán")
    quantity = models.IntegerField(default=0, db_column='quantily', verbose_name="Tồn kho")
    view = models.IntegerField(default=0, verbose_name="Lượt xem")
    rating = models.FloatField(default=0, verbose_name="Đánh giá")
    reviews = models.IntegerField(default=0, verbose_name="Số đánh giá")
    
    # Khóa ngoại liên kết với bảng Category
    category = models.ForeignKey(
        Category, 
        on_delete=models.DO_NOTHING, 
        db_column='category_id',
        verbose_name="Danh mục"
    )

    class Meta:
        managed = False
        db_table = 'products'
        verbose_name = "Sản phẩm"
        verbose_name_plural = "Sản phẩm"

    def __str__(self):
        return self.name


# =============================================================================
# 3. USER - Bảng người dùng/khách hàng
# =============================================================================
class ClientUser(models.Model):
    """
    Bảng: users
    Mục đích: Lưu thông tin khách hàng đăng ký
    """
    email = models.CharField(max_length=45, verbose_name="Email")
    password = models.CharField(max_length=45, verbose_name="Mật khẩu")
    role = models.CharField(max_length=45, default='user', verbose_name="Vai trò")

    class Meta:
        managed = False
        db_table = 'users'
        verbose_name = "Khách hàng"
        verbose_name_plural = "Khách hàng"
    
    def __str__(self):
        return self.email or "Không có email"


# =============================================================================
# 4. ORDER - Bảng đơn hàng
# =============================================================================
class Order(models.Model):
    """
    Bảng: orders
    Mục đích: Lưu thông tin đơn hàng
    Liên kết: Mỗi đơn hàng thuộc 1 khách hàng (ForeignKey -> ClientUser)
    """
    user = models.ForeignKey(ClientUser, on_delete=models.DO_NOTHING, verbose_name="Khách hàng")
    code = models.CharField(max_length=45, verbose_name="Mã đơn hàng")
    status = models.CharField(max_length=45, default='pending', verbose_name="Trạng thái")
    
    class Meta:
        managed = False
        db_table = 'orders'
        verbose_name = "Đơn hàng"
        verbose_name_plural = "Đơn hàng"

    def __str__(self):
        return f"Đơn #{self.code}"


# =============================================================================
# 5. ORDER DETAIL - Bảng chi tiết đơn hàng
# =============================================================================
class OrderDetail(models.Model):
    """
    Bảng: order_detalls
    Mục đích: Lưu chi tiết từng sản phẩm trong đơn hàng
    Liên kết: 
        - Mỗi chi tiết thuộc 1 đơn hàng (ForeignKey -> Order)
        - Mỗi chi tiết chứa 1 sản phẩm (ForeignKey -> Product)
    """
    order = models.ForeignKey(Order, on_delete=models.DO_NOTHING, verbose_name="Đơn hàng")
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING, verbose_name="Sản phẩm")
    quantily = models.IntegerField(default=1, verbose_name="Số lượng")
    price = models.FloatField(verbose_name="Giá lúc mua")

    class Meta:
        managed = False
        db_table = 'order_detalls'
        verbose_name = "Chi tiết đơn"
        verbose_name_plural = "Chi tiết đơn"


# =============================================================================
# 6. POST - Bảng bài viết/tin tức
# =============================================================================
class Post(models.Model):
    """
    Bảng: main_post
    Mục đích: Lưu bài viết, tin tức trên website
    """
    title = models.CharField(max_length=200, verbose_name="Tiêu đề")
    content = models.TextField(verbose_name="Nội dung")
    created_at = models.DateTimeField(verbose_name="Ngày tạo")
    updated_at = models.DateTimeField(verbose_name="Ngày cập nhật")
    is_published = models.BooleanField(default=True, verbose_name="Đã xuất bản")

    class Meta:
        managed = False
        db_table = 'main_post'
        verbose_name = "Bài viết"
        verbose_name_plural = "Bài viết"

    def __str__(self):
        return self.title