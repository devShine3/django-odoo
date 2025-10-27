from django.urls import path
from . import views
# from .views import CustomerList
from .views import customer_page
from .views import home

urlpatterns = [
    # path('customers/', views.get_customers),          # default Odoo 15
    # path('customers/<version>/', views.get_customers) # specify version 15 or 18
    # path('customers/', CustomerList.as_view(), name='customer-list'),
    # path('customers-page/', customer_page),
    path('', home, name='home'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]
