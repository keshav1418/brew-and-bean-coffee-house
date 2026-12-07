from decimal import Decimal

from django.core.management.base import BaseCommand

from shop.models import Category, MenuItem

MENU_DATA = [
    ('d1', 'Golden Caramel Macchiato', 'Rich house espresso combined with Madagascar vanilla syrup, velvet steamed milk, and a golden caramel drizzle.', '249', 'drinks', ['Hot/Iced', 'Bestseller'], ['Oat Milk Available'], 'https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=600&q=80', True, False),
    ('d2', 'Ember Dark Velvet Mocha', 'Rich dark cocoa blended with double-shot espresso, velvet steamed milk, and dark chocolate curls.', '279', 'drinks', ['Hot/Iced', 'Bestseller'], ['Vegan Option'], 'https://images.unsplash.com/photo-1572442388796-11668a67e53d?auto=format&fit=crop&w=600&q=80', True, False),
    ('d3', 'Artisanal Vanilla Cold Brew', 'Slow-steeped for 20 hours, infused with Madagascar vanilla bean and smooth cream over ice.', '229', 'drinks', ['Iced', 'Popular'], ['Low Sugar Option'], 'https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&w=600&q=80', True, False),
    ('d4', 'Kyoto Nitro Cold Draft', 'Infused with nitrogen for a naturally sweet flavor and cascading velvety micro-foam crema head.', '269', 'drinks', ['Iced', 'Draft Roast'], ['Zero Sugar'], 'https://images.unsplash.com/photo-1461023058943-07fcbe16d735?auto=format&fit=crop&w=600&q=80', False, False),
    ('d5', 'Ceremonial Oat Matcha Cloud', 'First-harvest Uji Japanese green tea whisked with silky oat milk and cold sweet cream foam.', '299', 'drinks', ['Hot/Iced', 'New'], ['Vegan', 'Dairy Free'], 'https://images.unsplash.com/photo-1536256263959-770b48d82b0a?auto=format&fit=crop&w=600&q=80', True, True),
    ('d6', 'Classic Cappuccino Roast', 'Equal parts deep house espresso brew, hot steamed milk, and thick foam cushion.', '199', 'drinks', ['Hot', 'Classic'], ['Nut Free'], 'https://images.unsplash.com/photo-1534778101976-62847782c213?auto=format&fit=crop&w=600&q=80', False, False),
    ('d7', 'Hazelnut Praline Espresso', 'Double espresso shot layered with toasted hazelnut syrup, oat milk, and crushed praline dust.', '259', 'drinks', ['Hot/Iced', 'Popular'], ['Contains Nuts'], 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=600&q=80', True, False),
    ('d8', 'Spanish Cream Iced Latte', 'Espresso combined with sweetened condensed milk and cold whole milk over cubed crystal ice.', '289', 'drinks', ['Iced', 'Bestseller'], ['Sweet Craving'], 'https://images.unsplash.com/photo-1551024709-8f23befc6f87?auto=format&fit=crop&w=600&q=80', True, False),
    ('d9', 'Cinnamon Spiced Cortado', 'Equal parts intense dark roast espresso and warm textured milk dusted with Korintje cinnamon.', '219', 'drinks', ['Hot', 'Bold Brew'], ['Gluten Free'], 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRn7qaakLSeK4x_eSzRn15CR9H279nySJKOEvBeXGp1fw&s', False, False),
    ('d10', 'Salted Caramel Iced Frappe', 'Blended ice espresso shake layered with sea salt caramel and topped with fresh whipped cream.', '279', 'drinks', ['Blended Iced', 'Popular'], ['Vegetarian'], 'https://images.unsplash.com/photo-1572490122747-3968b75cc699?auto=format&fit=crop&w=600&q=80', True, False),
    ('d11', 'Double Shot Flat White', 'Double ristretto espresso shot poured with silky micro-foamed milk for a velvety coffee texture.', '219', 'drinks', ['Hot', 'Espresso Special'], ['Nut Free'], 'https://images.unsplash.com/photo-1577968897966-3d4325b36b61?auto=format&fit=crop&w=600&q=80', True, True),
    ('d12', 'Irish Cream Velvet Cold Brew', '20-hour cold brew infused with non-alcoholic Irish cream syrup and vanilla sweet cold foam.', '249', 'drinks', ['Iced', 'Cold Brew'], ['Low Calorie'], 'https://images.unsplash.com/photo-1517256064527-09c73fc73e38?auto=format&fit=crop&w=600&q=80', False, True),
    ('d13', 'Vietnamese Drip Iced Coffee', 'Traditional slow-drip Robusta roast stirred with sweet condensed milk over crushed ice.', '239', 'drinks', ['Iced', 'Bold Roast'], ['Sweet Craving'], 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=600&q=80', True, True),
    ('d14', 'Iced Brown Sugar Oat Shaken Espresso', 'Double espresso shaken with brown sugar and cinnamon over ice, topped with creamy oat milk.', '289', 'drinks', ['Iced', 'Bestseller'], ['Vegan', 'Dairy Free'], 'https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&w=600&q=80', True, True),
    ('d15', 'Single-Origin Ethiopian Pour-Over', 'Artisanal hand pour-over coffee featuring floral jasmine, wild blueberry, and citrus bergamot notes.', '279', 'drinks', ['Hot', 'Single Origin'], ['Zero Sugar', 'Black Coffee'], 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=600&q=80', False, False),
    ('d16', 'Affogato Gelato Espresso', 'Scoop of creamy Madagascar vanilla bean gelato drowned in a piping hot double shot of dark espresso.', '229', 'drinks', ['Dessert Coffee', 'Popular'], ['Vegetarian'], 'https://images.unsplash.com/photo-1592663527359-cf6642f54cff?auto=format&fit=crop&w=600&q=80', True, True),
    ('f1', 'Flaky Butter Croissant', 'Authentic French recipe baked fresh daily with 84% European cultured butter.', '179', 'food', ['Fresh Baked', 'Bestseller'], ['Vegetarian'], 'https://images.unsplash.com/photo-1555507036-ab1f4038808a?auto=format&fit=crop&w=600&q=80', True, False),
    ('f2', 'Avocado Poached Egg Sourdough', 'Hass avocado smash, organic poached farm egg, chili flakes, and hemp seeds on toasted sourdough.', '349', 'food', ['Hot Breakfast', 'Chef Special'], ['Vegetarian'], 'https://images.unsplash.com/photo-1525351484163-7529414344d8?auto=format&fit=crop&w=600&q=80', True, True),
    ('f3', 'Warm Cinnamon Brown Sugar Roll', 'Soft brioche yeast dough filled with Korintje cinnamon and drizzled with cream cheese frosting.', '199', 'food', ['Sweet', 'Bakery Favorite'], ['Vegetarian'], 'https://images.unsplash.com/photo-1509440159596-0249088772ff?auto=format&fit=crop&w=600&q=80', True, False),
    ('f4', 'Smoked Turkey & Gruyere Panini', 'Hickory smoked turkey breast, aged Gruyere cheese, caramelized onions & honey mustard melt.', '399', 'food', ['Hot Lunch'], ['High Protein'], 'https://images.unsplash.com/photo-1528735602780-2552fd46c7af?auto=format&fit=crop&w=600&q=80', False, False),
    ('f5', 'Belgian Dark Chocolate Chip Muffin', 'Moist bakery muffin packed with 70% dark Belgian chocolate chunks and cocoa nib crust.', '169', 'food', ['Fresh Baked'], ['Vegetarian'], 'https://images.unsplash.com/photo-1607958996333-41aef7caefaa?auto=format&fit=crop&w=600&q=80', True, False),
    ('f6', 'Truffle Wild Mushroom Toastie', 'Sautéed wild mushrooms, white truffle oil, melted fontina cheese on artisanal sourdough.', '329', 'food', ['Hot Toastie', 'New'], ['Vegetarian'], 'https://images.unsplash.com/photo-1509722747041-616f39b57569?auto=format&fit=crop&w=600&q=80', False, True),
    ('f7', 'Almond Blueberry Danish Pastry', 'Flaky puff pastry filled with wild blueberry compote and toasted frangipane almond cream.', '189', 'food', ['Pastry'], ['Contains Nuts'], 'https://images.unsplash.com/photo-1509365465985-25d11c17e812?auto=format&fit=crop&w=600&q=80', False, False),
    ('n1', 'Honey Roasted Pistachio Latte', 'Real wild honey infused with roasted Mediterranean pistachio syrup, espresso, and steamed milk.', '299', 'new-drinks', ['Seasonal', 'New Drink'], ['Contains Nuts'], 'https://images.unsplash.com/photo-1541167760496-1628856ab772?auto=format&fit=crop&w=600&q=80', True, True),
    ('n2', 'Spiced Cinnamon Cold Cloud Brew', 'Signature cold brew topped with cinnamon spiced sweet cream cold foam and nutmeg dust.', '269', 'new-drinks', ['Seasonal', 'New Drink'], ['Gluten Free'], 'https://images.unsplash.com/photo-1517256064527-09c73fc73e38?auto=format&fit=crop&w=600&q=80', False, True),
    ('n3', 'Wild Berry Hibiscus Espresso Tonic', 'Sparkling botanical tonic water layered with wild berry hibiscus tea syrup and espresso shot.', '259', 'new-drinks', ['Seasonal', 'Refreshing'], ['Vegan', 'Zero Dairy'], 'https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?auto=format&fit=crop&w=600&q=80', False, True),
    ('n4', 'Salted Maple Pecan Latte', 'Pure Canadian maple syrup infused with toasted pecan praline, espresso, and warm oat milk.', '289', 'new-drinks', ['Seasonal', 'Chef Pick'], ['Vegan Available'], 'https://images.unsplash.com/photo-1579887829663-67706e62e6ac?auto=format&fit=crop&w=600&q=80', True, True),
    ('n5', 'Iced Tiramisu Cream Latte', 'Double shot espresso combined with mascarpone sweet cream, ladyfinger syrup, and Dutch cocoa dust.', '299', 'new-drinks', ['Seasonal', 'New Drink'], ['Sweet Treat'], 'https://images.unsplash.com/photo-1572442388796-11668a67e53d?auto=format&fit=crop&w=600&q=80', True, True),
]


class Command(BaseCommand):
    help = 'Seed the database with Brew & Bean menu items'

    def handle(self, *args, **options):
        created_count = 0
        updated_count = 0
        valid_slugs = {item[0] for item in MENU_DATA}

        stale_count = MenuItem.objects.exclude(slug__in=valid_slugs).count()
        MenuItem.objects.exclude(slug__in=valid_slugs).delete()

        for slug, name, description, price, category_name, tags, dietary, image, popular, new in MENU_DATA:
            category, _ = Category.objects.get_or_create(name=category_name)
            is_drink = category_name in ('drinks', 'new-drinks')
            menu_price = Decimal(price)
            if is_drink:
                menu_price = min(
                    max(menu_price + Decimal('220.00'), Decimal('200.00')),
                    Decimal('500.00'),
                )
            _, created = MenuItem.objects.update_or_create(
                slug=slug,
                defaults={
                    'name': name,
                    'description': description,
                    'price': menu_price,
                    'category': category,
                    'tags': tags,
                    'dietary': dietary,
                    'image': image,
                    'sizes': ['Small', 'Medium', 'Large'] if is_drink else ['Regular'],
                    'milk_options': ['Whole Milk', 'Oat Milk', 'Almond Milk', 'Skim Milk'] if is_drink else [],
                    'extras': [{'id': 'extra-shot', 'label': 'Extra shot (+₹40)', 'price': 40}] if is_drink else [],
                    'is_popular': popular,
                    'is_new': new,
                    'is_available': True,
                },
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        Category.objects.filter(items__isnull=True).delete()

        self.stdout.write(
            self.style.SUCCESS(
                f'Menu seeded: {created_count} created, {updated_count} updated, {stale_count} removed.'
            )
        )
