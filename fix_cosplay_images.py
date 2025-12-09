import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MySite.settings')
django.setup()

from django.db import connection

# Cập nhật đường dẫn ảnh cho các sản phẩm Cosplay theo tên file thực tế
updates = [
    (24, 'main/img/cosplay/luffy_wano_outfit.png'),  # File này đúng rồi
    (25, 'main/img/cosplay/naruto_sage_mode.png'),   # File này đúng rồi
    (26, 'main/img/cosplay/scout_regiment_jacket.png'),  # File này đúng rồi
    (27, 'main/img/cosplay/Demon Slayer Uniform.png'),
    (28, 'main/img/cosplay/Yor Forger Dress.png'),
    (29, 'main/img/cosplay/Chainsaw Man Mask.png'),
    (30, 'main/img/cosplay/Akatsuki Cloak.png'),
    (31, 'main/img/cosplay/Hogwarts Robe.png'),
    (32, 'main/img/cosplay/Rem Maid Outfit.png'),
    (33, 'main/img/cosplay/Gojo Satoru Outfit.png'),
]

with connection.cursor() as cursor:
    for product_id, image_path in updates:
        cursor.execute("UPDATE products SET image = %s WHERE id = %s", [image_path, product_id])
        print(f"Da cap nhat ID {product_id}: {image_path}")

print("\n=== HOAN TAT ===")
