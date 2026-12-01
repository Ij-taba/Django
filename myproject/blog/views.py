from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse("Hello, World! This is my first Django app.")
def about(request):
    return HttpResponse("This is the about page of my first Django app.")
def get_product(request, product_id):
    return HttpResponse(f"This is the product page for product with ID: {product_id}")
def get_product_name(request, product_name):
    return HttpResponse(f"This is the product page for product with name: {product_name}")
def get_details(request, **kwargs):
    return HttpResponse(f"This is the product page for product with ID: {kwargs.get('product_id')} and name: {kwargs.get('product_name')}")
def get_page(request):
    content={
        "user":["Ijtaba","Ali"],
        "age": 25
    }
    return render(request, 'blog/show.html', {'title': 'My Page', 'content': 'This is my page content.', 'context': content})