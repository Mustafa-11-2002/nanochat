from flask import Flask, render_template, request, jsonify, session
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'lenskart_secret_key_2025'

# Product Database
PRODUCTS = [
    # Eyeglasses
    {
        'id': 1,
        'name': 'Classic Black Rectangle Frame',
        'category': 'eyeglasses',
        'price': 1500,
        'original_price': 2500,
        'discount': 40,
        'rating': 4.5,
        'reviews': 1250,
        'color': 'Black',
        'frame_type': 'Rectangle',
        'gender': 'Unisex',
        'material': 'Acetate',
        'image': 'https://images.unsplash.com/photo-1574258495973-f010dfbb5371?w=400',
        'description': 'Stylish black rectangle frame perfect for everyday wear. Lightweight and durable.',
        'features': ['Anti-glare coating', 'UV protection', 'Scratch resistant', 'Lightweight']
    },
    {
        'id': 2,
        'name': 'Round Gold Metal Frame',
        'category': 'eyeglasses',
        'price': 2000,
        'original_price': 3000,
        'discount': 33,
        'rating': 4.7,
        'reviews': 890,
        'color': 'Gold',
        'frame_type': 'Round',
        'gender': 'Unisex',
        'material': 'Metal',
        'image': 'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400',
        'description': 'Elegant round gold metal frame with a vintage touch.',
        'features': ['Premium metal', 'Adjustable nose pads', 'Anti-glare coating', 'UV protection']
    },
    {
        'id': 3,
        'name': 'Cat Eye Tortoise Frame',
        'category': 'eyeglasses',
        'price': 1800,
        'original_price': 2800,
        'discount': 36,
        'rating': 4.6,
        'reviews': 650,
        'color': 'Tortoise',
        'frame_type': 'Cat Eye',
        'gender': 'Women',
        'material': 'Acetate',
        'image': 'https://images.unsplash.com/photo-1577803645773-f96470509666?w=400',
        'description': 'Trendy cat eye frame with tortoise shell pattern.',
        'features': ['Fashion forward', 'Comfortable fit', 'Anti-glare coating', 'Durable']
    },
    {
        'id': 4,
        'name': 'Aviator Blue Light Glasses',
        'category': 'eyeglasses',
        'price': 1200,
        'original_price': 2000,
        'discount': 40,
        'rating': 4.4,
        'reviews': 1100,
        'color': 'Silver',
        'frame_type': 'Aviator',
        'gender': 'Unisex',
        'material': 'Metal',
        'image': 'https://images.unsplash.com/photo-1473496169904-658ba7c44d8a?w=400',
        'description': 'Classic aviator style with blue light blocking technology.',
        'features': ['Blue light filter', 'Anti-glare', 'UV protection', 'Lightweight metal']
    },
    # Sunglasses
    {
        'id': 5,
        'name': 'Wayfarer Black Sunglasses',
        'category': 'sunglasses',
        'price': 2500,
        'original_price': 4000,
        'discount': 38,
        'rating': 4.8,
        'reviews': 2100,
        'color': 'Black',
        'frame_type': 'Wayfarer',
        'gender': 'Unisex',
        'material': 'Acetate',
        'image': 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400',
        'description': 'Iconic wayfarer sunglasses with polarized lenses.',
        'features': ['Polarized lenses', '100% UV protection', 'Scratch resistant', 'Premium quality']
    },
    {
        'id': 6,
        'name': 'Aviator Gold Sunglasses',
        'category': 'sunglasses',
        'price': 3000,
        'original_price': 5000,
        'discount': 40,
        'rating': 4.9,
        'reviews': 1800,
        'color': 'Gold',
        'frame_type': 'Aviator',
        'gender': 'Unisex',
        'material': 'Metal',
        'image': 'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400',
        'description': 'Classic aviator sunglasses with gold frame and gradient lenses.',
        'features': ['Gradient lenses', 'Polarized', '100% UV protection', 'Premium metal']
    },
    {
        'id': 7,
        'name': 'Oversized Square Sunglasses',
        'category': 'sunglasses',
        'price': 2200,
        'original_price': 3500,
        'discount': 37,
        'rating': 4.6,
        'reviews': 950,
        'color': 'Brown',
        'frame_type': 'Square',
        'gender': 'Women',
        'material': 'Acetate',
        'image': 'https://images.unsplash.com/photo-1508296695146-257a814070b4?w=400',
        'description': 'Fashionable oversized square sunglasses for a bold look.',
        'features': ['Oversized design', 'UV protection', 'Polarized', 'Trendy style']
    },
    {
        'id': 8,
        'name': 'Sport Wrap Sunglasses',
        'category': 'sunglasses',
        'price': 1800,
        'original_price': 2800,
        'discount': 36,
        'rating': 4.5,
        'reviews': 720,
        'color': 'Black',
        'frame_type': 'Wrap',
        'gender': 'Men',
        'material': 'Polycarbonate',
        'image': 'https://images.unsplash.com/photo-1556306535-0f09a537f0a3?w=400',
        'description': 'Performance sport sunglasses with wrap-around design.',
        'features': ['Sport design', 'Impact resistant', 'UV protection', 'Non-slip grip']
    },
    # Contact Lenses
    {
        'id': 9,
        'name': 'Daily Disposable Contact Lenses',
        'category': 'contact-lenses',
        'price': 800,
        'original_price': 1200,
        'discount': 33,
        'rating': 4.7,
        'reviews': 3200,
        'color': 'Clear',
        'frame_type': 'N/A',
        'gender': 'Unisex',
        'material': 'Hydrogel',
        'image': 'https://images.unsplash.com/photo-1614013184421-6d6f7c0cb6c1?w=400',
        'description': 'Comfortable daily disposable contact lenses (30 pack).',
        'features': ['Daily disposable', 'High oxygen permeability', 'UV protection', 'Moisture rich']
    },
    {
        'id': 10,
        'name': 'Monthly Contact Lenses',
        'category': 'contact-lenses',
        'price': 600,
        'original_price': 900,
        'discount': 33,
        'rating': 4.6,
        'reviews': 2800,
        'color': 'Clear',
        'frame_type': 'N/A',
        'gender': 'Unisex',
        'material': 'Silicone Hydrogel',
        'image': 'https://images.unsplash.com/photo-1614013184421-6d6f7c0cb6c1?w=400',
        'description': 'Premium monthly contact lenses (6 pack).',
        'features': ['Monthly replacement', 'Breathable', 'UV protection', 'Extended comfort']
    },
    # Accessories
    {
        'id': 11,
        'name': 'Premium Eyewear Case',
        'category': 'accessories',
        'price': 300,
        'original_price': 500,
        'discount': 40,
        'rating': 4.4,
        'reviews': 1500,
        'color': 'Black',
        'frame_type': 'N/A',
        'gender': 'Unisex',
        'material': 'Leather',
        'image': 'https://images.unsplash.com/photo-1584036561566-baf8f5f1b144?w=400',
        'description': 'Durable leather eyewear case with soft interior.',
        'features': ['Premium leather', 'Soft interior', 'Compact design', 'Protective']
    },
    {
        'id': 12,
        'name': 'Lens Cleaning Kit',
        'category': 'accessories',
        'price': 200,
        'original_price': 350,
        'discount': 43,
        'rating': 4.5,
        'reviews': 2200,
        'color': 'Blue',
        'frame_type': 'N/A',
        'gender': 'Unisex',
        'material': 'Microfiber',
        'image': 'https://images.unsplash.com/photo-1556656793-08538906a9f8?w=400',
        'description': 'Complete lens cleaning kit with spray and microfiber cloth.',
        'features': ['Streak-free cleaning', 'Safe for all lenses', 'Portable', 'Reusable cloth']
    }
]

@app.route('/')
def home():
    """Homepage"""
    featured_products = [p for p in PRODUCTS if p['rating'] >= 4.7][:6]
    return render_template('index.html', featured_products=featured_products)

@app.route('/products')
def products():
    """Product listing page"""
    category = request.args.get('category', 'all')
    
    if category == 'all':
        filtered_products = PRODUCTS
    else:
        filtered_products = [p for p in PRODUCTS if p['category'] == category]
    
    return render_template('products.html', products=filtered_products, category=category)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if not product:
        return "Product not found", 404
    
    # Get related products from same category
    related = [p for p in PRODUCTS if p['category'] == product['category'] and p['id'] != product_id][:4]
    
    return render_template('product_detail.html', product=product, related_products=related)

@app.route('/cart')
def cart():
    """Shopping cart page"""
    cart_items = session.get('cart', [])
    
    # Get full product details for cart items
    cart_products = []
    total = 0
    for item in cart_items:
        product = next((p for p in PRODUCTS if p['id'] == item['id']), None)
        if product:
            cart_product = product.copy()
            cart_product['quantity'] = item['quantity']
            cart_product['subtotal'] = product['price'] * item['quantity']
            cart_products.append(cart_product)
            total += cart_product['subtotal']
    
    return render_template('cart.html', cart_items=cart_products, total=total)

@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    """Add item to cart"""
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    if 'cart' not in session:
        session['cart'] = []
    
    cart = session['cart']
    
    # Check if product already in cart
    existing_item = next((item for item in cart if item['id'] == product_id), None)
    
    if existing_item:
        existing_item['quantity'] += quantity
    else:
        cart.append({'id': product_id, 'quantity': quantity})
    
    session['cart'] = cart
    session.modified = True
    
    return jsonify({'success': True, 'cart_count': len(cart)})

@app.route('/api/cart/update', methods=['POST'])
def update_cart():
    """Update cart item quantity"""
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity')
    
    if 'cart' in session:
        cart = session['cart']
        item = next((item for item in cart if item['id'] == product_id), None)
        
        if item:
            if quantity <= 0:
                cart.remove(item)
            else:
                item['quantity'] = quantity
            
            session['cart'] = cart
            session.modified = True
            
            return jsonify({'success': True})
    
    return jsonify({'success': False})

@app.route('/api/cart/remove', methods=['POST'])
def remove_from_cart():
    """Remove item from cart"""
    data = request.get_json()
    product_id = data.get('product_id')
    
    if 'cart' in session:
        cart = session['cart']
        cart = [item for item in cart if item['id'] != product_id]
        session['cart'] = cart
        session.modified = True
        
        return jsonify({'success': True})
    
    return jsonify({'success': False})

@app.route('/api/products/search')
def search_products():
    """Search products"""
    query = request.args.get('q', '').lower()
    
    if not query:
        return jsonify([])
    
    results = [
        {
            'id': p['id'],
            'name': p['name'],
            'price': p['price'],
            'image': p['image'],
            'category': p['category']
        }
        for p in PRODUCTS
        if query in p['name'].lower() or query in p['category'].lower()
    ]
    
    return jsonify(results[:10])

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
