from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Pet, Product, Customer, Order, Category
from .forms import PetForm, ProductForm, CustomerForm, OrderForm, CategoryForm


# ─── Dashboard ────────────────────────────────────────────────────────────────

def home(request):
    context = {
        'total_pets': Pet.objects.filter(is_available=True).count(),
        'total_products': Product.objects.filter(is_available=True).count(),
        'total_customers': Customer.objects.count(),
        'total_orders': Order.objects.count(),
        'recent_orders': Order.objects.select_related('customer').order_by('-order_date')[:5],
        'available_pets': Pet.objects.filter(is_available=True)[:6],
    }
    return render(request, 'index.html', context)


# ─── Pets ──────────────────────────────────────────────────────────────────────

def pet_list(request):
    pets = Pet.objects.all().order_by('-created_at')
    return render(request, 'pets/list.html', {'pets': pets})


def pet_add(request):
    form = PetForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Pet added successfully!')
        return redirect('pet_list')
    return render(request, 'form.html', {'form': form, 'title': 'Add Pet', 'back_url': 'pet_list'})


def pet_edit(request, id):
    pet = get_object_or_404(Pet, id=id)
    form = PetForm(request.POST or None, instance=pet)
    if form.is_valid():
        form.save()
        messages.success(request, 'Pet updated successfully!')
        return redirect('pet_list')
    return render(request, 'form.html', {'form': form, 'title': 'Edit Pet', 'back_url': 'pet_list'})


def pet_delete(request, id):
    pet = get_object_or_404(Pet, id=id)
    pet.delete()
    messages.success(request, 'Pet deleted.')
    return redirect('pet_list')


# ─── Products ──────────────────────────────────────────────────────────────────

def product_list(request):
    products = Product.objects.select_related('category').order_by('-created_at')
    return render(request, 'products/list.html', {'products': products})


def product_add(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Product added successfully!')
        return redirect('product_list')
    return render(request, 'form.html', {'form': form, 'title': 'Add Product', 'back_url': 'product_list'})


def product_edit(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        messages.success(request, 'Product updated successfully!')
        return redirect('product_list')
    return render(request, 'form.html', {'form': form, 'title': 'Edit Product', 'back_url': 'product_list'})


def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    messages.success(request, 'Product deleted.')
    return redirect('product_list')


# ─── Customers ─────────────────────────────────────────────────────────────────

def customer_list(request):
    customers = Customer.objects.order_by('-created_at')
    return render(request, 'customers/list.html', {'customers': customers})


def customer_add(request):
    form = CustomerForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Customer added successfully!')
        return redirect('customer_list')
    return render(request, 'form.html', {'form': form, 'title': 'Add Customer', 'back_url': 'customer_list'})


def customer_edit(request, id):
    customer = get_object_or_404(Customer, id=id)
    form = CustomerForm(request.POST or None, instance=customer)
    if form.is_valid():
        form.save()
        messages.success(request, 'Customer updated successfully!')
        return redirect('customer_list')
    return render(request, 'form.html', {'form': form, 'title': 'Edit Customer', 'back_url': 'customer_list'})


def customer_delete(request, id):
    customer = get_object_or_404(Customer, id=id)
    customer.delete()
    messages.success(request, 'Customer deleted.')
    return redirect('customer_list')


# ─── Orders ────────────────────────────────────────────────────────────────────

def order_list(request):
    orders = Order.objects.select_related('customer').prefetch_related('items').order_by('-order_date')
    return render(request, 'orders/list.html', {'orders': orders})


def order_add(request):
    form = OrderForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Order created successfully!')
        return redirect('order_list')
    return render(request, 'form.html', {'form': form, 'title': 'Create Order', 'back_url': 'order_list'})


def order_edit(request, id):
    order = get_object_or_404(Order, id=id)
    form = OrderForm(request.POST or None, instance=order)
    if form.is_valid():
        form.save()
        messages.success(request, 'Order updated successfully!')
        return redirect('order_list')
    return render(request, 'form.html', {'form': form, 'title': 'Edit Order', 'back_url': 'order_list'})


def order_delete(request, id):
    order = get_object_or_404(Order, id=id)
    order.delete()
    messages.success(request, 'Order deleted.')
    return redirect('order_list')


def order_detail(request, id):
    order = get_object_or_404(Order, id=id)
    return render(request, 'orders/detail.html', {'order': order})


# ─── Categories ────────────────────────────────────────────────────────────────

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'categories/list.html', {'categories': categories})


def category_add(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Category added!')
        return redirect('category_list')
    return render(request, 'form.html', {'form': form, 'title': 'Add Category', 'back_url': 'category_list'})


def category_edit(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        messages.success(request, 'Category updated!')
        return redirect('category_list')
    return render(request, 'form.html', {'form': form, 'title': 'Edit Category', 'back_url': 'category_list'})


def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    messages.success(request, 'Category deleted.')
    return redirect('category_list')
