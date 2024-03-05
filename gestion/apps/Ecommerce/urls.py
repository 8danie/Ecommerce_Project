from django.urls import path
from . import views
from gestion.settings.settings import DEBUG, MEDIA_URL, MEDIA_ROOT
from django.conf.urls.static import static

urlpatterns = [
    path("", views.index, name="home"),
    path('<int:myid>', views.detail, name="detail"),
    # path("category/", views.CategoryView.as_view(), name="category"),
    # path("registration/", views.CustomerRegistrationView.as_view(),
    #     name="registration"),
    # path('login/', views.LoginPageView.as_view(), name='login'),

]
if DEBUG:
    urlpatterns += static(
        MEDIA_URL, document_root=MEDIA_ROOT)
