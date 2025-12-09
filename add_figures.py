import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MySite.settings')
django.setup()

from main.models import Product

figures_data = [
    {'name': 'Albedo - Overlord', 'image': 'main/img/figures/albedo.png', 'description': 'Giám sát viên Great Tomb of Nazarick, Quỷ Succubus. Series: Overlord', 'price': 4200000, 'quantity': 10, 'category_id': 11},
    {'name': 'Asuka Langley - Evangelion', 'image': 'main/img/figures/asuka.png', 'description': 'Phi công Evangelion Unit-02, tính cách tsundere. Series: Neon Genesis Evangelion', 'price': 3800000, 'quantity': 8, 'category_id': 11},
    {'name': 'Kurumi Tokisaki - Date A Live', 'image': 'main/img/figures/kurumi.png', 'description': 'Tinh linh nguy hiểm nhất, sở hữu khả năng điều khiển thời gian. Series: Date A Live', 'price': 5200000, 'quantity': 5, 'category_id': 11},
    {'name': 'Marin Kitagawa - My Dress-Up Darling', 'image': 'main/img/figures/marin.png', 'description': 'Nữ sinh gyaru mê cosplay, là bạn gái của Gojou. Series: My Dress-Up Darling', 'price': 4800000, 'quantity': 12, 'category_id': 11},
    {'name': 'Houshou Marine - Hololive', 'image': 'main/img/figures/marine.png', 'description': 'VTuber thuộc thế hệ thứ 3 của Hololive, biệt danh Senchou (Thuyền trưởng). Series: Hololive Production', 'price': 5500000, 'quantity': 6, 'category_id': 11},
    {'name': 'Hatsune Miku - Vocaloid', 'image': 'main/img/figures/miku.png', 'description': 'Diva ảo (Vocaloid) nổi tiếng toàn cầu, biểu tượng văn hóa Pop Nhật Bản. Series: Vocaloid', 'price': 4500000, 'quantity': 15, 'category_id': 11},
    {'name': 'Rem - Re:Zero', 'image': 'main/img/figures/rem.png', 'description': 'Người hầu gái (maid) có mái tóc xanh lam, rất được yêu thích. Series: Re:Zero', 'price': 4600000, 'quantity': 10, 'category_id': 11},
    {'name': 'Saber Artoria Pendragon - Fate', 'image': 'main/img/figures/saber.png', 'description': 'Servant Class Saber, được biết đến là Vua Arthur. Series: Fate/stay night', 'price': 5800000, 'quantity': 7, 'category_id': 11},
    {'name': 'Yor Forger - SPY x FAMILY', 'image': 'main/img/figures/yor.png', 'description': 'Sát thủ tài năng với mật danh Thorn Princess, vợ hợp đồng của Loid Forger. Series: SPY x FAMILY', 'price': 5100000, 'quantity': 9, 'category_id': 11},
    {'name': 'Ai Hoshino - Oshi no Ko', 'image': 'main/img/figures/ai.png', 'description': 'Thần tượng (Idol) nổi tiếng, mẹ của các nhân vật chính. Series: Oshi no Ko', 'price': 5300000, 'quantity': 8, 'category_id': 11},
]

from django.db import connection

for fig in figures_data:
    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO products (name, image, description, price, quantily, view, category_id, rating, reviews)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, [fig['name'], fig['image'], fig['description'], fig['price'], fig['quantity'], 0, fig['category_id'], 4.5, 0])
    print(f"Da them: {fig['name']}")

print(f"\n=== HOAN TAT: Da them {len(figures_data)} figure moi ===")
