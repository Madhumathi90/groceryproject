from django.urls import path
from . import views

urlpatterns = [

path('',views.home,name="home"),

path('register/',views.register),

path('login/',views.login),

path('product/<int:id>/',views.product_detail),

path('add/<int:id>/',views.add_to_cart),

path('cart/',views.cart,name="cart"),

path('checkout/',views.checkout),

path('payment/',views.payment),

path('success/',views.success),

path('logout/',views.logout),
]