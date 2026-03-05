"""
URL configuration for ojaoba project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from productApp import views
from django.conf import settings
from django.conf.urls.static import static
from userApp.views import SignUpView, profileView, editProfile

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.getHome, name = 'home'),
    path("products/", views.getProducts , name = 'products'),
    path("get-product/<int:product_id>/", views.getProductbyId, name= "get-product"),
    path("add-product/", views.addProduct, name= "add-product"),
    path("add-image/<int:product_id>/", views.addImage, name= "add-image"),
    path("add-feature/<int:product_id>/", views.addFeature, name= "add-feature"),
    path("add-product/<int:product_id>/", views.editProduct, name= "edit-product"),
    path("delete-product/<int:product_id>/", views.deleteProduct, name="delete-product"),
    path("delete-image/<int:image_id>/", views.deleteImage, name="delete-image"),
    path("product/<int:product_id>/add-feature/", views.addFeature, name="add-feature"),
    path(
        "product/<int:product_id>/feature/<int:feature_id>/edit/",
        views.editFeature,
        name="edit-feature"
    ),
    path("feature/<int:feature_id>/delete/", views.deleteFeature, name="delete-feature"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/signup/", SignUpView.as_view(), name="signup"),
    path("profile/<int:id>/", profileView, name="profile"),
    path("edit-profile/<int:id>/", editProfile, name="edit-profile"),
    # path('', views.product_list, name='product_list'),
    # path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    # # path('cart/', views.view_cart, name='view_cart'),
    # path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
]



urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)