import qrcode
import os
import io
from flask import Flask, render_template,url_for, request, redirect,flash,session,jsonify,send_file

app = Flask(__name__)
app.secret_key='your_secret_key'

@app.route('/')
def Mini_project():
    products = [
        {"name": "Natraj Pencil", "price": 100, "image": 'natraj_pencil.jpg',"category":"Pencil"},
        {"name": "Racer Gel Pen", "price": 50, "image": 'racer_gel_pen.jpg',"category":"Pens"},
        {"name": "Scrap Paper", "price": 180, "image": 'scrap_paper.jpg',"category":"Craft"},
        {"name": "Faber Castell Drawing Pencil", "price": 60, "image": 'faber_castell_drawing_pencil.jpg',"category":"Pencil"},
        {"name": "Ruler", "price": 30, "image":'ruler.jpg',"category":"Others"},
        {"name": "Eraser", "price": 12, "image":'eraser.jpg',"category":"Others"},
        {"name": "Doms Coloring Pencil", "price": 99, "image": 'doms_coloring_pencil.jpg',"category":"Craft"},
        {"name": "Doms Wax Crayons", "price": 150, "image": 'doms_wax_crayons.jpg',"category":"Craft"},
    ]
    return render_template('Mini_project.html', products=products)

@app.route('/submit_signup', methods=['POST'])
def submit_signup():
    name = request.form.get('name')
    age = request.form.get('age')
    gender = request.form.get('gender')
    phone = request.form.get('phone')
    email = request.form.get('email')
    print("New signup:")
    print(f"Name: {name}, Age: {age}, Gender: {gender}, Phone: {phone}, Email: {email}")

    return redirect('/')
   
@app.route('/shop')
def shop():
    selected_categories = request.args.getlist("category")
    products = [
        {'id':1,"title": "Natraj Pencil", "price": 100, "image": url_for('static', filename='natraj_pencil.jpg'), "category":"Pencil","description":"Phir se Champion"},

        {'id':2,"title": "Apsara Pencil", "price": 150, "image": url_for('static', filename='apsara_pencil.jpg'),"category":"Pencil","description":"Extra marks for good handwriting"},

        {'id':3,"title": "Doms Pencil", "price": 180, "image": url_for('static', filename='doms_pencil.jpg'),  "category":"Pencil","description":"Every Ambition Needs Preparation"},

        {'id':4,"title": "Faber Castell Drawing Pencil", "price": 60 , "image": url_for('static', filename='faber_castell_drawing_pencil.jpg'), "category":"Pencil","description":"Faber Castell Drawing Pencil for sketching and shading."},

        {'id':5,"title": "MOHAK Artist Pencil Kit Set", "price": 300, "image": url_for('static', filename='mohak_artist_pencil_kit_set.jpg'), "category":"Pencil","description":"MOHAK Artist Pencil Kit Set for drawing, sketching and shading for students."},

        {'id':6,"title": "Artists Fine Art Graphite Pencil", "price": 250, "image": url_for('static', filename='artists_fine_art_graphite_pencil.jpg'),"category" : "Pencil","description":"Artists Fine Art Graphite Pencil set of 5."},

        {'id':7,"title": "Doms Drawing Pencil", "price": 255, "image": url_for('static', filename='doms_drawing_pencil.jpg'), "category":"Pencil" ,"description":"Doms Drawing and sketching Graphite Pencil- Grade HB,2B,4B,6B,8B,10B."},

        {'id':8,"title": "Levin Art sketching Pencil", "price": 350, "image": url_for('static', filename='Levin_art_sketching_pencil.jpg'),"category":"Pencil", "description":"Levin Art sketching Pencil kit 42 pcs with zippered carrying case."},

        {'id':9,"title": "Brustro Artists' FINEART Graphite Pencil", "price": 300, "image":url_for('static',filename='brustro_artists_fineart_graphite_pencil.jpg'), "category":"Pencil", "description":"Brustro Artists' FINEART Graphite Pencil set of 12."},

        {'id':10,"title": "Corslet Pencil ", "price": 200, "image": url_for('static', filename='corslet_pencil.jpg'),"category":"Pencil","description":"Corslet Pencil for drawing, Graphite sketching Pencil."},

        {'id':11,"title": "Camlin Mechanical Pencil", "price": 65, "image": url_for('static', filename='camlin_mechanical_pencil.jpg'),"category":"Pencil","description":"Camlin 3-in-1 Mechanical Pencil."},

        {'id':12,"title": "Flair Move Mechanical Pencil", "price": 165, "image": url_for('static', filename='flair_move_mechanical_pencil.jpg'),"category":"Pencil","description":"Flair Move 0.7 Mechanical Pencil."},

        {'id':13,"title": "Brustro Mechanical Pencil", "price": 285, "image": url_for('static', filename='brustro_mechanical_pencil.jpg'),"category":"Pencil","description":"BRUSTRO Mechanical Pencil Set with Eraser."},

        {'id':14,"title": "Racer Gel Pen", "price": 50, "image": url_for('static', filename='racer_gel_pen.jpg'),"category":"Pens","description":"Racer Blue Gel Pen."},


        {'id':15,"title": "Pentonic Gel Pen", "price": 120, "image": url_for('static', filename='pentonic_gel_pen.jpg'),"category":"Pens","description":"Pentonic 0.6mm Gel Pen Blister Pack."},

        {'id':16,"title": "Pilot Ink Roller Pen ", "price": 200, "image": url_for('static', filename='pilot_ink_roller_pen.jpg'),"category":"Pens","description":"Pilot Hi-Techpoint V7 0.7mm Fine Point Pure Liquid Ink Roller Ball Pen."},

        {'id':17,"title": "Jaravik Gel Pen", "price": 50, "image": url_for('static', filename='jaravik_gel_pen.jpg'),"category":"Pens","description":"Jaravik Gel Pens for Writing, 5Pcs Gel Pen with comfortable and soft grip for smooth writing."},

        {'id':18,"title": "Pilot V7 black gel pen", "price": 125, "image": url_for('static', filename='pilot_v7_black_gel_pen.jpg'),"category":"Pens","description":"Pilot v7 Hi-Techpoint Roller Ball Pen with Cartridge System."},

        {'id':19,"title": "Pentonic black gel pen", "price": 170, "image": url_for('static', filename='pentonic_black_gel_pen.jpg'),"category":"Pens","description":"Pentonic 0.6mm black Gel pen and refill combo."},

        {'id':20,"title": "Pentonic Multicolor Pen", "price": 100, "image": url_for('static', filename='pentonic_multicolor_pen.jpg'), "category":"Pens", "description":"Pentonic Multicolor Glitter Gel pen."},

        {'id':21,"title": "Classmate Gel Pen ", "price": 90, "image": url_for('static', filename='classmate_gel_pen.jpg'),"category":"Pens","description":"Classmate multicolor gel pen."},

        {'id':22,"title": "Cello butterflow", "price": 150, "image": url_for('static',filename ='cello_butterflow.jpg'), "category":"Pens","description":"Cello butterflow simply ball pen set."},

        {'id':23,"title": "Pentonic ball point pen", "price": 160, "image": url_for('static', filename='pentonic_ball_point_pen.jpg'),"category":"Pens","description":"Pentonic 0.7mm ball point pen tumbler pack."},

        {'id':24,"title": "Reynolds Blue ball pen", "price": 130, "image": url_for('static', filename='reynolds_blue_ball_point_pen.jpg'),"category":"Pens","description":"Reynolds 045 Fine Carbure blue ballpen."},

        {'id':25,"title": "Flair Ezee click ball pen", "price": 160, "image": url_for('static', filename='flair_ezee_click_ball_pen.jpg'),"category":"Pens","description":"Flair Ezee Click Ball pen pouch 0.7mm to 1mm Tip size"},

        {'id':26,"title": "WIN guide ball pen", "price": 175, "image": url_for('static', filename='win_guide_ball_pen.jpg'),"category":"Pens","description":"WIN guide ball pens."},

        {'id':27,"title": "Scrap Paper", "price": 180, "image": url_for('static', filename='scrap_paper.jpg'),"category":"Craft","description":"Crapbook For kids, A4 Size approx."},

        {'id':28,"title": "Doms Coloring Pencil", "price": 99, "image": url_for('static', filename='doms_coloring_pencil.jpg'),"category":"Craft","description":"Doms Coloring Pencil."},

        {'id':29,"title": "Doms Wax Crayons", "price": 150, "image": url_for('static', filename='doms_wax_crayons.jpg'),"category":"Craft","description":"Doms Wax Crayons."},

        {'id':30,"title": "Fevicryl Mould It Clay Set", "price": 290, "image": url_for('static', filename='fevicryl_mould_it_clay_set.jpg'),"category":"Craft","description":"Fevicryl Mould It Clay resin harderner Kit."},

        {'id':31,"title": "Brustro A4 craft paper pack", "price": 160, "image": url_for('static', filename='brustro_a4_craft_paper_pack.jpg'),"category":"Craft","description":"brustro copytinta multicolored craft paper soft shade."},

        {'id':32,"title": "Camel Fabrica Arcrylic colours", "price": 240, "image": url_for('static', filename='camel_fabrica_arcrylic_colours.jpg'),"category":"Craft","description":"Camel Fabrica Arcrylic colours set 10 shades."},

        {'id':33,"title": "Aizelx Best Craft Paper set", "price": 235, "image": url_for('static', filename='aizelx_best_craft_paper_set.jpg'),"category":"Craft","description":"Aizelx Best Craft Paper set of 2."},

        {'id':34,"title": "Youva Craft Paper", "price": 60, "image": url_for('static', filename='youva_craft_paper.jpg'),"category":"Craft","description":"Youva Craft Paper multicolor set of 2."},

        {'id':35,"title": "Beadsnfashion", "price": 250, "image": url_for('static', filename='beadsnfashion.jpg'),"category":"Craft","description":"Beadsnfashion glass seed beads neon and opaque DIY kit"},

        {'id':36,"title": "AstonAndia Miniature Paint Brush", "price": 150, "image": url_for('static', filename='astonAndia_miniature_paint_Brush.jpg'), "category":"Craft", "description":"AstonAndia Miniature Paint Brush."},

        {'id':37,"title": "Doms Modeling Clay", "price": 130, "image": url_for('static', filename='doms_modeling_clay.jpg'),"category":"Craft","description":"Doms Modeling Clay 12 shades."},

        {'id':38,"title": "acrylic paint set", "price": 275, "image": url_for('static', filename='acrylic_paint_set.jpg'),"category":"Craft","description":"acrylic paint set."},

        {'id':39,"title": "Writing Set", "price": 250, "image": url_for('static', filename='writing_set.jpg'),"category":"others","description":"contains pencil,eraser,sharpener,ruler."},
]

    if selected_categories:
        filtered_products = [p for p in products if p.get("category") in selected_categories]
    else:
        filtered_products = products
    return render_template('shop.html', products=filtered_products, selected_categories=selected_categories)
    
@app.route('/about')
def oaboutus():
    return render_template('oaboutus.html')

@app.route('/contact')
def ocontactwe():
    return render_template('ocontactwe.html')

@app.route('/contact_submit', methods=['POST'])
def contact_submit():
    name = request.form.get('name')
    email = request.form.get('email')
    subject = request.form.get('subject')
    message = request.form.get('message')

    # You can log or save the data
    print(f"New contact form submission:\nName: {name}\nEmail: {email}\nSubject: {subject}\nMessage: {message}")

    flash("your message has been sent successfully!")
    return redirect(url_for('ocontactwe'))

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    title = request.form['title']
    price = float(request.form['price'])

    cart = session.get('cart', [])
    cart.append({'title': title, 'price': price})
    session['cart'] = cart  # Re-assign to session
    session.modified = True

    return redirect(url_for('ocart'))

@app.route('/ocart', methods=['GET', 'POST'])
def ocart():
    if 'cart' not in session:
        session['cart'] = []

    if request.method == 'POST':
        try:
            price_str = request.form.get('product_price', '').strip()
            price = float(price_str) if price_str else 0.0

            product = {
                'id': request.form.get('product_id', ''),
                'title': request.form.get('product_title', ''),
                'price': price,
                'image': request.form.get('product_image', ''),
                'quantity': 1
            }
            session['cart'].append(product)
            session.modified = True
        except Exception as e:
            print("Error adding product to cart:", repr(e))
   
    for product in session['cart']:
       if 'quantity' not in product:
           product['quantity'] = 5  # or default quantity you want

    # Convert all prices in session['cart'] to float before rendering:
    for product in session['cart']:
        try:
            product['price'] = float(product['price'])
        except (ValueError, TypeError):
            product['price'] = 0.0

    total = sum(product['price'] * product.get('quantity',1) for product in session['cart'])
    print("Cart contents:",session.get('cart',[]))
    return render_template('ocart.html', cart=session['cart'],total=total)

@app.route('/remove_from_cart/<product_id>')
def remove_from_cart(product_id):
    if 'cart' in session:
        session['cart'] = [product for product in session['cart'] if product['id'] != product_id]
        session.modified = True
    return redirect(url_for('ocart'))

@app.route('/clear_cart')
def clear_cart():
    session.pop('cart', None)
    return redirect(url_for('ocart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        form = request.form
        form_data = {
            'first_name': form.get('first_name'),
            'last_name': form.get('last_name'),
            'address': form.get('address'),
            'pincode': form.get('pincode'),
            'state': form.get('state'),
            'city': form.get('city')
        }
        session['form_data'] = form_data
        return redirect(url_for('payment'))
    else:
        return render_template('checkout.html')

@app.route('/payment')
def payment():
    data = session.get('form_data')
    if not data:
        return redirect(url_for('home'))

    # Real UPI payment data (replace with your actual UPI ID and amount)
    upi_id = "sanjanas1602@oksbi"
    name = f"{data['first_name']} {data['last_name']}"
    amount = "100"  # Set dynamically if needed
    note = "Stationery Order Payment"

    upi_link = f"upi://pay?pa={upi_id}&pn={name}&tn={note}&am={amount}&cu=INR"

    # Create QR code for UPI
    img = qrcode.make(upi_link)
    qr_path = os.path.join('static', 'qr.png')
    img.save(qr_path)

    return render_template('payment.html', data=data)
@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=8000,debug=True)