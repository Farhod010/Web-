import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from full.models import Category, Product

def seed_data():
    cats_data = ['Smartfonlar', 'Noutbuklar', 'Quloqchinlar']
    for name in cats_data:
        Category.objects.get_or_create(name=name)
    
    products_data = [
        { 'name': 'iPhone 15 Pro 256GB', 'category': 'Smartfonlar', 'price': 1100, 'stock': 15, 'image': 'https://images.unsplash.com/photo-1696446701796-da61225697cc?w=400', 'description': "Eng so'nggi Apple smartfoni. Ajoyib kamera va tezkor processor." },
        { 'name': 'MacBook Air M2', 'category': 'Noutbuklar', 'price': 1250, 'stock': 8, 'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400', 'description': 'Yengil va kuchli noutbuk. Dasturlash va dizayn uchun mos.' },
        { 'name': 'Sony WH-1000XM5', 'category': 'Quloqchinlar', 'price': 350, 'stock': 20, 'image': 'https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=400', 'description': 'Eng yaxshi shovqinni pasaytiruvchi texnologiyaga ega quloqchin.' }
    ]
    
    for p_data in products_data:
        cat = Category.objects.get(name=p_data['category'])
        Product.objects.get_or_create(
            name=p_data['name'],
            category=cat,
            defaults={
                'price': p_data['price'],
                'stock': p_data['stock'],
                'image': p_data['image'],
                'description': p_data['description']
            }
        )
    print("Seeding complete!")

if __name__ == '__main__':
    seed_data()
