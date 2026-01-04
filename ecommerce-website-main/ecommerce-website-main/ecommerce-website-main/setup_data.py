from app import app, db, User, Category, Product
from werkzeug.security import generate_password_hash

with app.app_context():
    db.create_all()
    
    # Create admin user
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            email='admin@example.com',
            password_hash=generate_password_hash('admin123'),
            is_admin=True
        )
        db.session.add(admin)
    
    # Create categories
    categories_data = ['Electronics', 'Clothing', 'Books', 'Home & Garden']
    for cat_name in categories_data:
        if not Category.query.filter_by(name=cat_name).first():
            category = Category(name=cat_name)
            db.session.add(category)
    
    db.session.commit()
    
    # Create sample products
    electronics = Category.query.filter_by(name='Electronics').first()
    clothing = Category.query.filter_by(name='Clothing').first()
    books = Category.query.filter_by(name='Books').first()
    home_garden = Category.query.filter_by(name='Home & Garden').first()
    
    products_data = [
        # Electronics
        {'name': 'Smartphone', 'price': 599.99, 'description': 'Latest smartphone with advanced features', 'category_id': electronics.id, 'stock': 50, 'image_url': '/static/images/smartphone.svg'},
        {'name': 'Laptop', 'price': 999.99, 'description': 'High-performance laptop for work and gaming', 'category_id': electronics.id, 'stock': 25, 'image_url': '/static/images/laptop.svg'},
        {'name': 'Wireless Headphones', 'price': 149.99, 'description': 'Premium noise-canceling headphones', 'category_id': electronics.id, 'stock': 75, 'image_url': '/static/images/headphones.svg'},
        {'name': 'Smart Watch', 'price': 299.99, 'description': 'Fitness tracking smartwatch', 'category_id': electronics.id, 'stock': 40, 'image_url': '/static/images/smartwatch.svg'},
        {'name': 'Tablet', 'price': 399.99, 'description': '10-inch tablet for entertainment and productivity', 'category_id': electronics.id, 'stock': 30, 'image_url': '/static/images/tablet.svg'},
        {'name': 'Gaming Console', 'price': 499.99, 'description': 'Next-gen gaming console', 'category_id': electronics.id, 'stock': 20, 'image_url': '/static/images/console.svg'},
        
        # Clothing
        {'name': 'T-Shirt', 'price': 19.99, 'description': 'Comfortable cotton t-shirt', 'category_id': clothing.id, 'stock': 100, 'image_url': '/static/images/tshirt.svg'},
        {'name': 'Jeans', 'price': 49.99, 'description': 'Classic blue jeans', 'category_id': clothing.id, 'stock': 75, 'image_url': '/static/images/jeans.svg'},
        {'name': 'Hoodie', 'price': 39.99, 'description': 'Warm and cozy hoodie', 'category_id': clothing.id, 'stock': 60, 'image_url': '/static/images/hoodie.svg'},
        {'name': 'Sneakers', 'price': 89.99, 'description': 'Comfortable running sneakers', 'category_id': clothing.id, 'stock': 45, 'image_url': '/static/images/sneakers.svg'},
        {'name': 'Dress Shirt', 'price': 34.99, 'description': 'Professional dress shirt', 'category_id': clothing.id, 'stock': 55, 'image_url': '/static/images/dress_shirt.svg'},
        {'name': 'Winter Jacket', 'price': 79.99, 'description': 'Warm winter jacket', 'category_id': clothing.id, 'stock': 35, 'image_url': '/static/images/jacket.svg'},
        
        # Books
        {'name': 'Python Programming', 'price': 29.99, 'description': 'Complete guide to Python programming', 'category_id': books.id, 'stock': 80, 'image_url': '/static/images/python_book.svg'},
        {'name': 'Web Development', 'price': 34.99, 'description': 'Modern web development techniques', 'category_id': books.id, 'stock': 65, 'image_url': '/static/images/web_dev_book.svg'},
        {'name': 'Data Science Handbook', 'price': 39.99, 'description': 'Essential data science concepts', 'category_id': books.id, 'stock': 50, 'image_url': '/static/images/data_science_book.svg'},
        {'name': 'Fiction Novel', 'price': 14.99, 'description': 'Bestselling fiction novel', 'category_id': books.id, 'stock': 90, 'image_url': '/static/images/fiction_book.svg'},
        {'name': 'Cookbook', 'price': 24.99, 'description': 'Delicious recipes for home cooking', 'category_id': books.id, 'stock': 70, 'image_url': '/static/images/cookbook.svg'},
        {'name': 'Self-Help Guide', 'price': 19.99, 'description': 'Personal development and motivation', 'category_id': books.id, 'stock': 85, 'image_url': '/static/images/selfhelp_book.svg'},
        
        # Home & Garden
        {'name': 'Coffee Maker', 'price': 79.99, 'description': 'Programmable coffee maker', 'category_id': home_garden.id, 'stock': 40, 'image_url': '/static/images/coffee_maker.svg'},
        {'name': 'Plant Pot Set', 'price': 24.99, 'description': 'Set of decorative plant pots', 'category_id': home_garden.id, 'stock': 60, 'image_url': '/static/images/plant_pots.svg'},
        {'name': 'Garden Tools', 'price': 45.99, 'description': 'Essential gardening tool set', 'category_id': home_garden.id, 'stock': 35, 'image_url': '/static/images/garden_tools.svg'},
        {'name': 'Throw Pillow', 'price': 16.99, 'description': 'Decorative throw pillow', 'category_id': home_garden.id, 'stock': 80, 'image_url': '/static/images/throw_pillow.svg'},
        {'name': 'LED Lamp', 'price': 32.99, 'description': 'Modern LED desk lamp', 'category_id': home_garden.id, 'stock': 50, 'image_url': '/static/images/led_lamp.svg'},
        {'name': 'Storage Basket', 'price': 18.99, 'description': 'Woven storage basket', 'category_id': home_garden.id, 'stock': 65, 'image_url': '/static/images/storage_basket.svg'}
    ]
    
    for product_data in products_data:
        if not Product.query.filter_by(name=product_data['name']).first():
            product = Product(**product_data)
            db.session.add(product)
    
    db.session.commit()
    print("Database setup complete!")