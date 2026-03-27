from flask import Flask, render_template_string

app = Flask(__name__)

menu = [
    {"name": "Cappuccino", "price": 149, "img": "https://images.unsplash.com/photo-1509042239860-f550ce710b93"},
    {"name": "Latte", "price": 169, "img": "https://images.unsplash.com/photo-1523942839745-7848d7c4b0c9"},
    {"name": "Belgian Waffle", "price": 149, "img": "https://images.unsplash.com/photo-1562376552-0d160a2f238d"},
    {"name": "Chicken Burger", "price": 169, "img": "https://images.unsplash.com/photo-1550547660-d9450f859349"},
    {"name": "Oreo Shake", "price": 169, "img": "https://images.unsplash.com/photo-1572490122747-3968b75cc699"},
    {"name": "Mojito", "price": 99, "img": "https://images.unsplash.com/photo-1551024601-bec78aea704b"}
]

html = """
<!DOCTYPE html>
<html>
<head>
<title>INIZIO Cafe</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>

<style>
body { margin:0; font-family:Arial; background:#111; color:white;}
header { background:linear-gradient(135deg,#ff7b00,#ff3c00); padding:30px; text-align:center;}

.menu { display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:15px; padding:20px;}
.card { background:#1e1e1e; border-radius:10px; padding:10px; text-align:center;}
img { width:100%; height:120px; object-fit:cover; border-radius:10px;}

.qty { display:flex; justify-content:center; align-items:center; margin:10px;}
.qty button { padding:5px 10px; margin:5px;}

button { background:#25D366; color:white; border:none; padding:10px; border-radius:5px; cursor:pointer;}

.checkout {
    position:fixed;
    bottom:0;
    width:100%;
    background:#222;
    padding:15px;
    text-align:center;
}

#qr {
    margin-top:10px;
}
</style>

<script>
let cart = {};

function updateQty(name, price, change){
    if(!cart[name]){
        cart[name] = {price:price, qty:0};
    }
    cart[name].qty += change;
    if(cart[name].qty < 0) cart[name].qty = 0;

    updateTotal();
    document.getElementById(name).innerText = cart[name].qty;
}

function updateTotal(){
    let total = 0;
    for(let item in cart){
        total += cart[item].price * cart[item].qty;
    }
    document.getElementById("total").innerText = "Total: ₹" + total;
}

function generateQR(){
    let total = 0;
    for(let item in cart){
        total += cart[item].price * cart[item].qty;
    }

    if(total === 0){
        alert("Add items first");
        return;
    }

    let upi = "upi://pay?pa=inizio@idfcbank&pn=INIZIO&am=" + total + "&cu=INR";

    document.getElementById("qr").innerHTML = "";
    new QRCode(document.getElementById("qr"), upi);
}

function sendWhatsApp(){
    let message = "Order from INIZIO Cafe:%0A";
    let total = 0;

    for(let item in cart){
        if(cart[item].qty > 0){
            message += item + " x" + cart[item].qty + " - ₹" + (cart[item].qty * cart[item].price) + "%0A";
            total += cart[item].qty * cart[item].price;
        }
    }

    message += "%0ATotal: ₹" + total + "%0A(Payment Done)";

    window.open("https://wa.me/919952077995?text=" + message, "_blank");
}
</script>

</head>

<body>

<header>
<h1>INIZIO CAFÉ ☕</h1>
<p>Order • Pay • Pickup</p>
</header>

<div class="menu">

{% for item in menu %}
<div class="card">
<img src="{{item.img}}">
<h3>{{item.name}}</h3>
<p>₹{{item.price}}</p>

<div class="qty">
<button onclick="updateQty('{{item.name}}', {{item.price}}, -1)">-</button>
<span id="{{item.name}}">0</span>
<button onclick="updateQty('{{item.name}}', {{item.price}}, 1)">+</button>
</div>

</div>
{% endfor %}

</div>

<div class="checkout">
<h3 id="total">Total: ₹0</h3>

<button onclick="generateQR()">📱 Generate UPI QR</button>
<button onclick="sendWhatsApp()">✅ Send Order on WhatsApp</button>

<div id="qr"></div>
</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, menu=menu)

if __name__ == "__main__":
    app.run(debug=True)