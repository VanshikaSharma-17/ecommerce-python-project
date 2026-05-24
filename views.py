from django.shortcuts import render,redirect,get_object_or_404
from .models import Product
from .models import Cart
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Wishlist
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


# Create your views here.

# Fetches the first 4 products of each category (e.g., jeans, footwear)
# Sends them to the home page.

def home(request):
    footwear = Product.objects.filter(category='footwear')[:4]          #Product.objects.filter(...) is a Django ORM query
    jeans = Product.objects.filter(category='jeans')[:4]
    tops = Product.objects.filter(category='tops')[:4]
    skincare = Product.objects.filter(category='skincare')[:4]

    context = {
        'footwear': footwear,
        'jeans': jeans,
        'tops': tops,
        'skincare': skincare,
    }
    return render(request, 'home.html',context)           #Renders the home.html page and sends the product data to it

# Displays all products in product.html.

def products(request):
    all_products = Product.objects.all()                     #get all product  from the database
    return render(request, 'product.html', {'products': all_products})

# Adds a product to the cart using Django session
# If the product is already in the cart, it increases quantity.
# Saves the updated cart back to the session and redirects to cart page.
@login_required
def add_to_cart(request, product_id):

    product = get_object_or_404(Product, id=product_id)      #get_object_or_404() tries to get the product with that id, or returns a 404 error if not found.
    
    cart = request.session.get('cart', {})                  #(temporary memory)Retrieves the cart from the user’s session. If it doesn’t exist, it starts as an empty dictionary
    
    product_id_str = str(product_id)          #Sessions store keys as strings, so this ensures the key matches.

    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1

    request.session['cart'] = cart                #Saves the updated cart back into the session.
    return redirect('cart')                        #Redirects the user to the cart page.

# Reads the session cart.
# Converts product IDs to real products.
# Calculates total price and individual item totals.
# Passes everything to the cart.html template.
@login_required
def cart_view(request):
    session_cart = request.session.get('cart', {})      #Gets the cart from the session           
    cart_items = []                                        #empty list to hold product info.
    total_price = 0                                      #calculate the total amount to be paid.

    for product_id, quantity in session_cart.items():
        product = get_object_or_404(Product, id=product_id)
        item_total = product.price * quantity
        total_price += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total': item_total
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price,
    })

# Increases quantity of a product in the session cart.
def increase_quantity(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
        request.session['cart'] = cart                 #Increases the quantity and updates the session.

    return redirect('cart')

# Decreases quantity.
# If quantity becomes 0, it removes the product.
def decrease_quantity(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        if cart[product_id] > 1:
            cart[product_id] -= 1
        else:
            del cart[product_id]
        request.session['cart'] = cart

    return redirect('cart')

# Fully removes the product from the session cart.
def remove_item(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart

    return redirect('cart')

# Renders your static About Us page.
def about(request):
    return render(request, 'about.html')

def product_detail(request, product_id):              #Fetches a single product by ID.
    product = Product.objects.get(id=product_id)
    return render(request, 'product_detail.html', {'product': product})


def checkout(request):
    # Get cart from session
    session_cart = request.session.get('cart', {})
    cart_items = []                          #empty list to hold the pdt info
    total_price = 0                          #calculate the total amount to be paid

    for product_id, quantity in session_cart.items():           #looping over all the products the user has added to their cart.and how many of that product the user wants.
        product = get_object_or_404(Product, id=product_id)
        item_total = product.price * quantity
        total_price += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total': item_total
        })

    if request.method == 'POST':                  #If user  submitted the form
        request.session['cart'] = {}              #Clear the cart after the order is placed.
        return redirect('thank_you')               #return the user to a thanku page

    #If it's just a regular GET request (user just opened the page),
    # show the checkout.html page with the list of items and the total price.
    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total_price': total_price,
    })

def thank_you(request):
    return render(request, 'thank_you.html')


# Add product to wishlist
@login_required
def add_to_wishlist(request, product_id):              #Gets the product by its ID.
    product = get_object_or_404(Product, id=product_id)
    # It gets the wishlist item if it already exists.
    # Or, it creates it if it doesn’t exist. why use?--avoids duplicate wishlist entries
    Wishlist.objects.get_or_create(user=request.user, product=product)
    return redirect('wishlist')

@login_required
def wishlist(request):
    # Fetches all wishlist entries from the Wishlist model for the current user.
    wishlist_items = Wishlist.objects.filter(user=request.user)
    return render(request, 'wishlist.html', {'wishlist_items': wishlist_items})

@login_required
def remove_from_wishlist(request, product_id):
    Wishlist.objects.filter(user=request.user, product_id=product_id).delete()
    return redirect('wishlist')

def footwear_view(request):
    products = Product.objects.filter(category='footwear')
    return render(request, 'footwear.html', {'products': products})

def jeans_view(request):
    products = Product.objects.filter(category='jeans')
    return render(request, 'jeans.html', {'products': products})

def tops_view(request):
    products = Product.objects.filter(category='tops')
    return render(request, 'tops.html', {'products': products})

def skincare_view(request):
    products = Product.objects.filter(category='skincare')
    return render(request, 'skincare.html', {'products': products})

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect

def signup_view(request):
    if request.method == 'POST':                 #Check if user submitted the form
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)             #Log in user after signup
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})


from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect('login')  # or home page
