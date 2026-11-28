from django.core.management.base import BaseCommand
from e_commerce.models import Category, Product


class Command(BaseCommand):
    help = 'Populate e-commerce database with sample products'

    def handle(self, *args, **kwargs):

        category_data = {
            'Electronics': 'Electronic devices and gadgets.',
            'Clothing': 'Fashion and everyday apparel.',
            'Home & Living': 'Home essentials and decorations.',
            'Accessories': 'Personal accessories and lifestyle items.',
            'Sports & Outdoors': 'Sports equipment and outdoor products.',
        }

        categories = {}

        for name, description in category_data.items():
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            categories[name] = category

        products = [
            # ELECTRONICS
            ('Wireless Bluetooth Headphones', 'Over-ear wireless headphones with noise cancellation.', 'Electronics', '2499.00', 35),
            ('Mechanical Gaming Keyboard', 'RGB mechanical keyboard with tactile switches.', 'Electronics', '1899.00', 20),
            ('Smart Fitness Watch', 'Smartwatch with fitness tracking features.', 'Electronics', '3299.00', 15),
            ('Portable Bluetooth Speaker', 'Compact wireless speaker with rich sound.', 'Electronics', '1499.00', 28),
            ('Wireless Mouse', 'Ergonomic wireless mouse for work and gaming.', 'Electronics', '599.00', 45),

            # CLOTHING
            ('Classic Cotton T-Shirt', 'Comfortable everyday cotton shirt.', 'Clothing', '399.00', 50),
            ('Casual Denim Jacket', 'Classic denim jacket for everyday outfits.', 'Clothing', '1299.00', 18),
            ('Slim Fit Jeans', 'Modern slim-fit denim jeans.', 'Clothing', '999.00', 30),
            ('Hooded Sweatshirt', 'Soft and comfortable hooded sweatshirt.', 'Clothing', '899.00', 25),
            ('Polo Shirt', 'Classic collared polo shirt.', 'Clothing', '549.00', 40),

            # HOME & LIVING
            ('Minimalist Desk Lamp', 'Modern LED desk lamp for study spaces.', 'Home & Living', '899.00', 25),
            ('Ceramic Coffee Mug', 'Reusable ceramic mug with minimalist design.', 'Home & Living', '249.00', 60),
            ('Decorative Wall Clock', 'Modern wall clock for home interiors.', 'Home & Living', '799.00', 20),
            ('Cotton Bedsheet Set', 'Soft cotton bedsheet set for comfortable sleep.', 'Home & Living', '1199.00', 15),
            ('Storage Organizer', 'Multi-purpose organizer for household items.', 'Home & Living', '399.00', 35),

            # ACCESSORIES
            ('Leather Wallet', 'Compact wallet with multiple card slots.', 'Accessories', '699.00', 30),
            ('Stainless Steel Water Bottle', 'Insulated bottle for everyday use.', 'Accessories', '499.00', 40),
            ('Classic Wristwatch', 'Simple wristwatch with a minimalist design.', 'Accessories', '1599.00', 12),
            ('Canvas Backpack', 'Durable backpack for school and travel.', 'Accessories', '899.00', 22),
            ('Sunglasses', 'Classic sunglasses for everyday wear.', 'Accessories', '599.00', 32),

            # SPORTS & OUTDOORS
            ('Adjustable Dumbbell Set', 'Adjustable dumbbells for home workouts.', 'Sports & Outdoors', '2199.00', 12),
            ('Yoga Mat', 'Non-slip exercise mat for yoga and fitness.', 'Sports & Outdoors', '699.00', 30),
            ('Basketball', 'Durable basketball for indoor and outdoor play.', 'Sports & Outdoors', '899.00', 18),
            ('Jump Rope', 'Lightweight skipping rope for cardio workouts.', 'Sports & Outdoors', '199.00', 50),
            ('Camping Lantern', 'Portable LED lantern for outdoor activities.', 'Sports & Outdoors', '549.00', 20),
        ]

        for name, description, category_name, price, stock in products:
            Product.objects.update_or_create(
                name=name,
                defaults={
                    'description': description,
                    'category': categories[category_name],
                    'price': price,
                    'stock': stock,
                    'image_url': '',
                    'is_available': stock > 0,
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated {len(products)} products '
                f'and {len(categories)} categories!'
            )
        )