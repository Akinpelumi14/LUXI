from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, ProductFeatures, ProductImage
from .forms import ProductForm, ImageForm, FeatureForm
from django.contrib.auth.decorators import login_required
# from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import user_passes_test
from .utils import is_staff_required, is_superuser_required
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings


# Create your views here.

def getHome(request):
    products = (Product.objects.all().prefetch_related("features", "images", "reviews").order_by("created_at").reverse())
    # products = Product.objects.filter(id=1)
    # products = Product.objects.filter(title= 'pRoduct 2')
    # products = Product.objects.filter(title_iexact = 'pRoduct 2')
    # products = Product.objects.filter(title_icontains = 'pRo')
    # products = Product.objects.filter(title_contains = 'pRo')
    # products = Product.objects.filter(quantity_gte=10)
    # product = Product.objects.get(id=1)
    # print(product.description)
    # print(products)
    
    return render(
        request,
        template_name="index.html",
        context={"products": products[0:4]}
    )


def getProducts(request):
    products = (Product.objects.all().prefetch_related("features", "images", "reviews").order_by("created_at").reverse())
    
    for prod in products:
        print(prod.images.all())
        
    return render(
        request,
        template_name="products.html",
        context={"products": products}
    )
    

def getProductbyId(request, product_id):
    
    # products = Product.objects.get(id=product_id)
    product = get_object_or_404(Product, id=product_id)
    return render(
        request,
        template_name="single_product.html",
        context={"product": product}
    )
    

@user_passes_test(is_superuser_required)
def addProduct(request):
    
    # print(request.user.email)
    
    if request.method == "POST":
        # request.POST.get("title")
        
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save(commit=False)
            form.created_by = request.user
            form.save()
            send_mail(
                subject = 'New Product Alert',
                message = f'A new product has been added by {request.user.first_name}{request.user.last_name}',
                from_email = f"<{settings.DEFAULT_FROM_EMAIL}>",
                recipient_list=[request.user.email],
                fail_silently=False
            )
            messages.success(request, 'Product Added successfully')
        else:
            messages.error(request, 'An error occured')
            
        return redirect('products')
    
    else:    
        form = ProductForm()
        return render(
            request,
            template_name= "product_form.html",
            context={
                "form":form,
                "Title": "Product Form"
            }
        )
        
@user_passes_test(is_superuser_required)
def editProduct(request, product_id):
    product =   get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            send_mail(
                subject = 'New Product Alert',
                message = f'A new product ID0{product.id}has been added by {request.user.first_name}{request.user.last_name}',
                from_email = f"<{settings.DEFAULT_FROM_EMAIL}>",
                recipient_list=[request.user.email],
                fail_silently=False
            )
            messages.success(request, 'Product edited successfully')
        else:
            messages.error(request, 'An error occured')
            
        return redirect("get-product", product.id)
        
    else:
        form = ProductForm(instance=product)
        return render(
            request,
            template_name="product_form.html",
            context={
                "form":form,
                'title': "Feature Form",
            }
        )

@user_passes_test(is_staff_required)
def addImage(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        form = ImageForm(request.POST or None, request.FILES or None)
        if form.is_valid():
            form = form.save(commit=False)
            form.product = product
            form.save()
            
        return redirect("get-product", product_id)
    
    else:
        form = ImageForm()
        return render(
            request,
            template_name="product_form.html",
            context={
                "form":form,
                "title": "Upload Image"
            }
        )
        
@user_passes_test(is_staff_required)
def deleteImage(request, image_id):
    image = get_object_or_404(ProductImage, id=image_id)
    product_id = image.product.id
    image.delete()
    return redirect("get-product", product_id)
    

@user_passes_test(is_staff_required)
def addFeature(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        form = FeatureForm(request.POST or None, request.FILES or None)
        if form.is_valid():
            form = form.save(commit=False)
            form.product = product
            form.save()
            
        return redirect("get-product", product_id)
    
    else:
        form = FeatureForm()
        return render(
            request,
            template_name="product_form.html",
            context={
                "form":form,
                'title': "Feature Form",
            }
        )
        
@user_passes_test(is_staff_required)
def editFeature(request, product_id, feature_id):
    product = get_object_or_404(Product, id=product_id)
    feature = get_object_or_404(ProductFeatures, id=feature_id, product=product)

    if request.method == "POST":
        form = FeatureForm(request.POST, instance=feature)
        if form.is_valid():
            form.save()
            return redirect("get-product", product.id)
    else:
        form = FeatureForm(instance=feature)

    return render(request, "product_form.html", {"form": form, "title": "Edit Feature"})

@user_passes_test(is_staff_required)
def deleteFeature(request, feature_id):
    feature = get_object_or_404(ProductFeatures, id=feature_id)
    product_id = feature.product.id
    feature.delete()
    return redirect("get-product", product_id)

@user_passes_test(is_superuser_required)
def deleteProduct(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect("products")


# def product_list(request):
#     products = Product.objects.all()
#     return render(request, 'shop/product_list.html', {'products': products})


# def add_to_cart(request, product_id):
#     product = get_object_or_404(Product, id=product_id)

#     cart = request.session.get('cart', {})

#     if str(product_id) in cart:
#         cart[str(product_id)]['quantity'] += 1
#     else:
#         cart[str(product_id)] = {
#             'title': product.title,
#             'price': float(product.price),
#             'quantity': 1,
#         }

#     request.session['cart'] = cart
#     request.session.modified = True

#     return redirect('view_cart')


# def view_cart(request):
#     cart = request.session.get('cart', {})
#     total = 0

#     for item in cart.values():
#         total += item['price'] * item['quantity']

#     return render(request, 'shop/cart.html', {
#         'cart': cart,
#         'total': total
#     })


# def remove_from_cart(request, product_id):
#     cart = request.session.get('cart', {})

#     if str(product_id) in cart:
#         del cart[str(product_id)]
#         request.session['cart'] = cart
#         request.session.modified = True

#     return redirect('view_cart')



# def editFeature(request, product_id):
#     product = get_object_or_404(Product, id=product_id)
#     features = product.features.all()

#     if request.method == "POST":
#         form = FeatureForm(request.POST, instance=product)
#         if form.is_valid():
#             form.save()
#             return redirect("get-product", features.product.id)

#     else:
#         form = FeatureForm(instance=feature)

#     return render(request, "product/edit_feature.html", {
#         "form": form,
#         "feature": product
#     })

        
    

