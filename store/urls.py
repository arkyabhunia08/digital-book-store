from django.urls import path

from . import views

urlpatterns = [
    path('register/',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('dashboard/',views.dashboard_view,name='dashboard'),
    path('',views.home),
    path('index/',views.home,name='index'),
    path('catalogue/',views.catalogue,name='catalogue'),
    path('home/',views.home_view,name='home'),
    path('catview/',views.cat_view,name='catview'),
    path('admin/',views.admin_view,name='admin'),
    path('product/<int:pk>',views.product_view,name='product'),
    path('placeorder/<int:ab>',views.place_order,name='placeorder'),
    path('orderdone/',views.order_done,name='orderdone')
]