from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import ProductForm, ProfileForm
from django.contrib import messages
from .models import Product, UserProfile
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.generic import ListView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

# Create your views here.


def home_view(request):
    return render(request, "testApp/index.html")


@login_required
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added succesfully")
            return redirect("product_list_view")
    else:
        form = ProductForm()
    return render(request, "testApp/add_product.html", {"form": form})


def product_list_view(request):
    products = Product.objects.all().order_by("-created_at")
    return render(request, "testApp/product_list.html", {"products": products})


class ProductList(LoginRequiredMixin, ListView):
    model = Product
    template_name = "product_list.html"
    context_object_name = "products"


def is_staff(user):
    return user.is_staff


@user_passes_test(is_staff)
def delete_product(request, pk):
    prod = Product.objects.get(id=pk)
    prod.delete()
    return redirect("product_list.html")


@login_required
def edit_profile(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)

    if profile.user != request.user:
        return render(request, "403_forbidden.html")


def profile_upload(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("Success")
