from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.core.cache import cache
from django.core.paginator import Paginator
from django.db.models.functions import Lower, Unaccent
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.generic import View
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet

from gestion.apps.Ecommerce import serializers
from gestion.apps.Ecommerce.models import Category, Departement, Product
from gestion.apps.Ecommerce.permissions import IsAdminAuthenticated

from . import forms


def index(request):
    # recuperation des departements depuis le cache s'ils existent
    departements = cache.get("departments")
    if departements is None:
        departements = Departement.objects.all()
        cache.set("departments", departements, settings.CACHE_TIMEOUT)

    item_name = request.GET.get("item-name")
    if item_name and item_name != "":
        departements = departements.annotate(
            name_unaccent_lower=Unaccent(Lower("name")),
            responsible_unaccent_lower=Unaccent(Lower("responsable")),
        ).filter(
            Q(name_unaccent_lower=item_name) | Q(responsible_unaccent_lower=item_name)
        )

    paginator = Paginator(departements, 3)
    page = request.GET.get("page")
    departements = paginator.get_page(page)

    # recuperation des categories depuis le cache s ils existent
    categories = cache.get("categories")
    if categories is None:
        categories = Category.objects.all()
        cache.set("categories", categories, settings.CACHE_TIMEOUT)

    paginator = Paginator(categories, 4)
    page = request.GET.get("page")
    categories = paginator.get_page(page)

    return render(
        request,
        "Ecommerce/index.html",
        {"departements": departements, "categories": categories},
    )


def allCategory(request):
    categories = Category.objects.annotate(total_products=Count("products"))
    item_name = request.GET.get("item-name")
    if item_name != "" and item_name is not None:
        categories = Category.objects.filter(name__icontains=item_name)

    paginator = Paginator(categories, 4)
    page = request.GET.get("page")
    categories = paginator.get_page(page)

    products = Product.objects.all()

    paginator = Paginator(products, 4)
    page = request.GET.get("page")
    products = paginator.get_page(page)

    return render(
        request,
        "Ecommerce/category.html",
        {"categories": categories, "products": products},
    )


def productView(request, category_id, product_id):
    if Category.objects.filter(id=category_id, is_active=True):
        if Product.objects.filter(id=product_id):
            products = Product.objects.filter(id=product_id).first
            context = {"products": products}
        else:
            messages.error(request, "No such product found")
            return redirect("category")
    else:
        messages.error(request, "No such category found")
        return redirect("category")
    return render(request, "Ecommerce/detailCategory.html", context)


def gallery(request):
    fProducts = cache.get("products")
    if fProducts is None:
        fProducts = Product.objects.all()
        cache.set("products", fProducts, settings.CACHE_TIMEOUT)

    paginator = Paginator(fProducts, 12)
    page = request.GET.get("page")
    fProducts = paginator.get_page(page)

    return render(request, "Ecommerce/gallery.html", {"fProducts": fProducts})


def about(request):
    return render(request, "Ecommerce/about.html")


def cart(request):
    return render(request, "Ecommerce/cart.html")


def checkout(request):
    return render(request, "Ecommerce/checkout.html")


def contact(request):
    return render(request, "Ecommerce/contact-us.html")


def account(request):
    return render(request, "Ecommerce/my-account.html")


def shop_detail(request):
    return render(request, "Ecommerce/shop-detail.html")


def shop(request):
    return render(request, "Ecommerce/shop.html")


def wishlist(request):
    return render(request, "Ecommerce/wishlist.html")


def signup(request):
    return render(request, "Ecommerce/signup.html")


class CategoryView(View):
    def get(self, request, val):
        category = Category.objects.get(id=val)
        total_price = Product.objects.filter(category=category).aggregate(
            total_price=Sum("price")
        )
        products = Product.objects.filter(category=val)
        title = Product.objects.filter(category=val).values("title")
        return render(request, "Ecommerce/category.html", locals())


class CustomerRegistrationView(View):
    def get(self, request):
        form = forms.CustomerRegistrationForm()
        return render(request, "Ecommerce/signup.html", locals())


class LoginPageView(View):
    form_class = forms.LoginForm
    template_name = "Ecommerce/login.html"

    def get(self, request):
        form = self.form_class()
        message = ""
        return render(
            request, self.template_name, context={"form": form, "message": message}
        )

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user is not None:
                login(request, user)
                return redirect("home")

        message = f'{"Login Failed !"}'

        return render(
            request, "Ecommerce/login.html", context={"form": form, "message": message}
        )


class CategoryViewset(ReadOnlyModelViewSet):
    serializer_class = serializers.CategorySerializer

    def get_queryset(self):
        return Category.objects.filter(is_active=True)


class AdminCategoryViewset(ModelViewSet):
    serializer_class = serializers.CategorySerializer

    permission_classes = [IsAdminAuthenticated]

    def get_queryset(self):
        return Category.objects.all()


class MultipleSerializerMixin:
    detail_serializer_class = None

    def get_serializer_class(self):
        if self.action == "retrieve" and self.detail_serializer_class is not None:
            return self.detail_serializer_class
        return super().get_serializer_class()


class ProductViewset(MultipleSerializerMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.ProductListSerializer
    detail_serializer_class = serializers.ProductDetailSerializer

    def get_queryset(self):
        products = cache.get("products")
        if products is None:
            products = Product.objects.all()
            cache.set("products", products, timeout=settings.CACHE_TIMEOUT)
        queryset = products
        category_id = self.request.GET.get("category")
        if category_id is not None:
            queryset = queryset.filter(category_id=category_id)
        return queryset

    @action(detail=True, methods=["post"])
    def disable(self, request, pk):
        self.get_object().disable()
        return Response()


class AdminProductViewset(MultipleSerializerMixin, ModelViewSet):
    serializer_class = serializers.ProductListSerializer
    detail_serializer_class = serializers.ProductDetailSerializer

    permission_classes = [IsAdminAuthenticated]

    def get_queryset(self):
        return Product.objects.all()
