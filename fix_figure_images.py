import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MySite.settings')
django.setup()

from django.db import connection

# Cập nhật đường dẫn ảnh cho các sản phẩm Figure theo tên file thực tế
updates = [
    (6, 'main/img/figures/Gojo Satoru Unlimited.png'),
    (7, 'main/img/figures/Luffy Gear 5 Nika.png'),
    (8, 'main/img/figures/Raiden Shogun Baal.png'),
]

with connection.cursor() as cursor:
    for product_id, image_path in updates:
        cursor.execute("UPDATE products SET image = %s WHERE id = %s", [image_path, product_id])
        print(f"Da cap nhat ID {product_id}: {image_path}")

print("\n=== HOAN TAT ===")
