from django.shortcuts import render
import xmlrpc.client
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import CustomerSerializer
from django.shortcuts import render, get_object_or_404
from .models import Product

# Create your views here.
# Odoo server info
# ODOO_SERVERS = {
#     "15": {"url": "http://localhost:15015", "db": "odoo15", "username": "admin", "password": "admin"},
#     "18": {"url": "http://localhost:18018", "db": "odoo18", "username": "admin", "password": "admin"},
# }

# def connect_odoo(version):
#     server = ODOO_SERVERS.get(version)
#     if not server:
#         return None, None, None
#     common = xmlrpc.client.ServerProxy(f"{server['url']}/xmlrpc/2/common")
#     uid = common.authenticate(server['db'], server['username'], server['password'], {})
#     models = xmlrpc.client.ServerProxy(f"{server['url']}/xmlrpc/2/object")
#     return server, uid, models

# @api_view(['GET'])
# def get_customers(request, version="15"):
#     server, uid, models = connect_odoo(version)
#     if not uid:
#         return Response({"error": "Authentication failed"})
#     partners = models.execute_kw(
#         server['db'], uid, server['password'],
#         'res.partner', 'search_read',
#         [[]], {'fields': ['id', 'name', 'email'], 'limit': 10}
#     )
#     return Response(partners)
def home(request):
    url = "http://localhost:15015"
    db = "odoo15"  # <-- exact database name
    username = "admin"
    password = "admin"

    # Login to Odoo
    common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
    uid = common.authenticate(db, username, password, {})

    models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

    # Fetch first 10 products
    products = models.execute_kw(
        db, uid, password,
        'product.template', 'search_read',
        [[]],
        {'fields': ['name', 'list_price', 'description', 'image_1920'], 'limit': 10}
    )

    return render(request, "home.html", {"products": products})

def product_detail(request, product_id):
    url = "http://localhost:15015"
    db = "odoo15"
    username = "admin"
    password = "admin"

    common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
    uid = common.authenticate(db, username, password, {})

    models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

    product = models.execute_kw(
        db, uid, password,
        "product.template", "search_read",
        [[["id", "=", product_id]]],
        {"fields": ["name", "list_price", "description", "detailed_type", 'image_1920'], "limit": 1}
    )

    return render(request, "detail.html", {"product": product[0]})


class CustomerList(APIView):
    def get(self, request):
        url = "http://localhost:15015"
        db = "odoo15"
        username = "admin"
        password = "admin"

        # Authenticate
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        uid = common.authenticate(db, username, password, {})
        if not uid:
            return Response({"error": "Authentication failed"}, status=400)

        # Fetch customers
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')
        partners = models.execute_kw(db, uid, password, 'res.partner', 'search_read', [[]], {'limit': 5})

        serializer = CustomerSerializer(partners, many=True)
        return Response(serializer.data)

def customer_page(request):
    return render(request, 'customers.html')