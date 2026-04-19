import os
import django
import random
from datetime import date, timedelta

# Setup django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saaf_backend.settings')
django.setup()

from wardrobe.models.user_model import User
from wardrobe.models.trip_model import Trip
from wardrobe.models.itinerary_model import ItineraryDay
from wardrobe.models.cloth_model import Cloth
from wardrobe.models.cloth_type_model import ClothType
from wardrobe.models.post_model import Post

def seed():
    print("Seeding data...")
    
    # 1. Demo User
    user, _ = User.objects.get_or_create(
        email='demo@dhobig.com',
        defaults={
            'name': 'Arihant Jain',
            'phone': '0000000000',
            'room_id': '101',
            'bed_number': '01',
            'password': 'demo1234'
        }
    )
    print(f"User: {user.name}")

    # 2. Cloth Types
    types = ['Topwear', 'Bottomwear', 'Outerwear', 'Footwear', 'Accessories']
    for t in types:
        ClothType.objects.get_or_create(name=t)

    # 3. Sample Clothes
    clothes_data = [
        {'name': 'Navy Cotton Shirt', 'category': 'Topwear', 'color': 'Navy', 'fabric': 'Cotton', 'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?q=80&w=1400&auto=format&fit=crop'},
        {'name': 'Dark Denim Jeans', 'category': 'Bottomwear', 'color': 'Indigo', 'fabric': 'Denim', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?q=80&w=1400&auto=format&fit=crop'},
        {'name': 'Linen Summer Dress', 'category': 'Outerwear', 'color': 'White', 'fabric': 'Linen', 'image': 'https://images.unsplash.com/photo-1495105787522-5334e3ffa0ef?q=80&w=1400&auto=format&fit=crop'},
        {'name': 'Classic White Sneakers', 'category': 'Footwear', 'color': 'White', 'fabric': 'Leather', 'image': 'https://images.unsplash.com/photo-1503341455253-b2e723bb3dbb?q=80&w=1400&auto=format&fit=crop'},
    ]

    for c in clothes_data:
        cloth_type = ClothType.objects.filter(name=c['category']).first()
        Cloth.objects.get_or_create(
            sso_id=user,
            barcode_id=f"SEED-{random.randint(1000, 9999)}",
            defaults={
                'cloth_type': cloth_type,
                'category_id': 0,
                'compulsory_image_path': c['image'],
                'metadata': {
                    'name': c['name'],
                    'brand': 'DhobiG',
                    'color': c['color'],
                    'fabric': c['fabric'],
                    'care': 'Machine wash cold',
                    'location': 'Wardrobe A',
                    'last_worn': '2 days ago',
                    'last_washed': '1 week ago'
                }
            }
        )

    # 4. Trip
    trip, _ = Trip.objects.get_or_create(
        user=user,
        title='Paris Fashion Week',
        defaults={
            'destination': 'Paris, FR',
            'start_date': date.today() + timedelta(days=5),
            'end_date': date.today() + timedelta(days=12)
        }
    )

    # 5. Itinerary Days
    for i in range(5):
        day_date = trip.start_date + timedelta(days=i)
        ItineraryDay.objects.get_or_create(
            trip=trip,
            date=day_date,
            defaults={
                'title': f"Paris Day {i+1}",
                'activity': f"Visiting {random.choice(['Eiffel Tower', 'Louvre Museum', 'Le Marais', 'Champs-Élysées', 'Sacre-Coeur'])} for fashion inspiration."
            }
        )

    # 6. Social Posts
    posts_data = [
        {'desc': 'Feeling the Paris vibes! #PFW', 'img': 'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1600&auto=format&fit=crop'},
        {'desc': 'Today\'s aesthetic: Minimalist monochrome.', 'img': 'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?q=80&w=1600&auto=format&fit=crop'},
        {'desc': 'Wardrobe reorganized! Ready for the week.', 'img': 'https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?q=80&w=1600&auto=format&fit=crop'},
    ]

    for p in posts_data:
        Post.objects.get_or_create(
            user=user,
            description=p['desc'],
            defaults={
                'image': p['img']
            }
        )

    print("Seeding complete!")

if __name__ == '__main__':
    seed()
