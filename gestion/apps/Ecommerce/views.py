from rest_framework.response import Response
from gestion.apps.Ecommerce.models import Category, Product
from rest_framework.viewsets import ReadOnlyModelViewSet, ModelViewSet
from rest_framework.decorators import action
from gestion.apps.Ecommerce.permissions import IsAdminAuthenticated
from gestion.apps.Ecommerce import serializers
from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.views.generic import View
from . import forms
from django.contrib.auth import login, authenticate
from django.utils.translation import gettext as _

def index(request):
    products = Product.objects.all()
    item_name = request.GET.get('item-name')
    if item_name != '' and item_name is not None:
        products = Product.objects.filter(title__icontains=item_name)

    paginator = Paginator(products, 4)
    page = request.GET.get('page')
    products = paginator.get_page(page)
    return render(request, 'Ecommerce/index.html', {'products': products})


def detail(request, myid):
    products = Product.objects.get(id=myid)
    return render(request, 'Ecommerce/detail.html', {'products': products})

def gallery(request):
    return render(request, 'Ecommerce/gallery.html')


def about(request):
    return render(request, 'Ecommerce/about.html')

def cart(request):
    return render(request, 'Ecommerce/cart.html')

def checkout(request):
    return render(request, 'Ecommerce/checkout.html')

def contact(request):
    return render(request, 'Ecommerce/contact-us.html')

def account(request):
    return render(request, 'Ecommerce/my-account.html')

def shop_detail(request):
    return render(request, 'Ecommerce/shop-detail.html')

def shop(request):
    return render(request, 'Ecommerce/shop.html')

def wishlist(request):
    return render(request, 'Ecommerce/wishlist.html')

class CategoryView(View):
    def get(self, request, val):
        products = Product.objects.filter(category=val)
        title = Product.objects.filter(category=val).values('title')
        return render(request, "Ecommerce/category.html", locals())


class CustomerRegistrationView(View):
    def get(self, request):
        form = forms.CustomerRegistrationForm()
        return render(request, "Ecommerce/registration.html", locals())


class LoginPageView(View):
    form_class = forms.LoginForm()
    template_name = 'Authentication/login.html'

    def get(self, request):
        form = self.form_class()
        message = ""
        return render(request, self.template_name,
                      context={'form': form, 'message': message})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
            )
            if user is not None:
                login(request, user)
                return redirect('home')

        message = f'{"Login Failed !"}'

        return render(request, 'Ecommerce/login.html',
                      context={'form': form, 'message': message})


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
        if self.action == 'retrieve' and self.detail_serializer_class is not None:
            return self.detail_serializer_class
        return super().get_serializer_class()


class ProductViewset(MultipleSerializerMixin, ReadOnlyModelViewSet):

    serializer_class = serializers.ProductListSerializer
    detail_serializer_class = serializers.ProductDetailSerializer

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        category_id = self.request.GET.get('category')
        if category_id is not None:
            queryset = queryset.filter(category_id=category_id)
        return queryset

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        self.get_object().disable()
        return Response()


class AdminProductViewset(MultipleSerializerMixin, ModelViewSet):

    serializer_class = serializers.ProductListSerializer
    detail_serializer_class = serializers.ProductDetailSerializer

    permission_classes = [IsAdminAuthenticated]

    def get_queryset(self):
        return Product.objects.all()
