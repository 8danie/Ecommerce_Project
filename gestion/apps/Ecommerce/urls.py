from django.urls import path
from . import views
from gestion.settings.settings import DEBUG, MEDIA_URL, MEDIA_ROOT
from django.conf.urls.static import static


urlpatterns = [
    path("", views.index, name="home"),
    path('<int:myid>', views.detail, name="detail"),
    path('gallery/', views.gallery, name="gallery"),
    path('about/', views.about, name="about"),
    path('cart/', views.cart, name="cart"),
    path('checkout/', views.checkout, name="checkout"),
    path('account/', views.account, name="account"),
    path('contact/', views.contact, name="contact"),
    path('shop_detail/', views.shop_detail, name="shop_detail"),
    path('shop/', views.shop, name="shop"),
    path('wishlist/', views.wishlist, name="wishlist"),
    path('category/', views.detailCategory, name="category"),

    path('login/', views.LoginPageView.as_view(), name="login"),
    path('signup/', views.CustomerRegistrationView.as_view(), name="signup"),

    # path("category/", views.CategoryView.as_view(), name="category"),
    # path("registration/", views.CustomerRegistrationView.as_view(),
    #     name="registration"),
    # path('login/', views.LoginPageView.as_view(), name='login'),
]
if DEBUG:
    urlpatterns += static(
        MEDIA_URL, document_root=MEDIA_ROOT)
