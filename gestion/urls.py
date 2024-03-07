"""Gestion URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from gestion.apps.Ecommerce import views
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.conf.urls.i18n import i18n_patterns


router = routers.SimpleRouter()
router.register('category', views.CategoryViewset, basename='category')
router.register('product', views.ProductViewset, basename='product')
router.register('admin/category', views.AdminCategoryViewset,
                basename='admin-category')
router.register('admin/product', views.AdminProductViewset,
                basename='admin-product')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls',
                              namespace='rest_framework')),
    path('api/', include(router.urls)),
    path('api/token/', TokenObtainPairView.as_view(),
         name='token_obtain_pair'),
    path('api/token/refresh', TokenRefreshView.as_view(),
         name='token_refresh'),

]

urlpatterns += i18n_patterns(
    path('', include('gestion.apps.Ecommerce.urls')),

)
