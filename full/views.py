from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Category, Product, Order, OrderItem, SellerApplication

def index(request):
    return render(request, 'full/index.html')

def api_init(request):
    categories = list(Category.objects.values('id', 'name'))
    products = []
    for p in Product.objects.all():
        products.append({
            'id': p.id,
            'name': p.name,
            'category': p.category.name,
            'price': float(p.price),
            'stock': p.stock,
            'image': p.image,
            'description': p.description
        })
    return JsonResponse({'categories': categories, 'products': products})

@csrf_exempt
def place_order(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            order = Order.objects.create(
                name=data['customerDetails']['name'],
                phone=data['customerDetails']['phone'],
                address=data['customerDetails']['address'],
                total=data['total'],
                status='new'
            )
            for item in data['items']:
                product = Product.objects.get(id=item['id'])
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=item['price'],
                    qty=item['qty']
                )
            return JsonResponse({'status': 'success', 'order_id': order.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)

@csrf_exempt
def seller_apply(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            app = SellerApplication.objects.create(
                name=data['name'],
                email=data['email'],
                phone=data['phone'],
                shop_name=data['shopName'],
                experience=data.get('experience', ''),
                document_image=data.get('documentImage', ''),
                status='pending'
            )
            return JsonResponse({'status': 'success', 'app_id': app.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)
