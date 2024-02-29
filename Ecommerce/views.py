from django.shortcuts import render, redirect
from . models import Product
from django.core.paginator import Paginator
from . import forms
from django.contrib.auth import login, authenticate
from django.views.generic import View
# Create your views here.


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
