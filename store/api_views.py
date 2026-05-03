from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Pet, Product, Customer, Order, OrderItem
from .serializers import (
    CategorySerializer, PetSerializer, ProductSerializer,
    CustomerSerializer, OrderSerializer, OrderCreateSerializer, OrderItemSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    """
    CRUD endpoints for product categories.
    GET    /api/categories/        - list all
    POST   /api/categories/        - create
    GET    /api/categories/{id}/   - retrieve
    PUT    /api/categories/{id}/   - update
    DELETE /api/categories/{id}/   - delete
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PetViewSet(viewsets.ModelViewSet):
    """
    CRUD endpoints for pets.
    Extra: GET /api/pets/available/ - only available pets
    """
    queryset = Pet.objects.all().order_by('-created_at')
    serializer_class = PetSerializer

    @action(detail=False, methods=['get'])
    def available(self, request):
        """Return only available pets."""
        pets = Pet.objects.filter(is_available=True)
        serializer = self.get_serializer(pets, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def toggle_availability(self, request, pk=None):
        """Toggle the is_available flag."""
        pet = self.get_object()
        pet.is_available = not pet.is_available
        pet.save()
        return Response({'id': pet.id, 'is_available': pet.is_available})


class ProductViewSet(viewsets.ModelViewSet):
    """
    CRUD endpoints for pet products/accessories.
    Extra: GET /api/products/by_category/?category_id=1
    """
    queryset = Product.objects.select_related('category').order_by('-created_at')
    serializer_class = ProductSerializer

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        category_id = request.query_params.get('category_id')
        if not category_id:
            return Response({'error': 'category_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        products = Product.objects.filter(category_id=category_id, is_available=True)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)


class CustomerViewSet(viewsets.ModelViewSet):
    """
    CRUD endpoints for customers.
    Extra: GET /api/customers/{id}/orders/ - get all orders for a customer
    """
    queryset = Customer.objects.all().order_by('-created_at')
    serializer_class = CustomerSerializer

    @action(detail=True, methods=['get'])
    def orders(self, request, pk=None):
        customer = self.get_object()
        orders = customer.orders.all().order_by('-order_date')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)


class OrderViewSet(viewsets.ModelViewSet):
    """
    CRUD endpoints for orders.
    Extra: GET /api/orders/by_status/?status=pending
           POST /api/orders/{id}/add_item/
    """
    queryset = Order.objects.select_related('customer').prefetch_related('items').order_by('-order_date')

    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer

    @action(detail=False, methods=['get'])
    def by_status(self, request):
        order_status = request.query_params.get('status')
        if not order_status:
            return Response({'error': 'status param required'}, status=status.HTTP_400_BAD_REQUEST)
        orders = Order.objects.filter(status=order_status)
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        """
        Add an item to an existing order.
        Body: { "pet": 1, "quantity": 1, "unit_price": 150.00 }
        OR:   { "product": 2, "quantity": 3, "unit_price": 25.00 }
        """
        order = self.get_object()
        data = request.data.copy()
        data['order'] = order.id
        serializer = OrderItemSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            order.calculate_total()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def change_status(self, request, pk=None):
        """Change order status. Body: { "status": "confirmed" }"""
        order = self.get_object()
        new_status = request.data.get('status')
        valid_statuses = [s[0] for s in Order.STATUS_CHOICES]
        if new_status not in valid_statuses:
            return Response(
                {'error': f'Invalid status. Choose from: {valid_statuses}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        order.status = new_status
        order.save()
        return Response({'id': order.id, 'status': order.status})


class OrderItemViewSet(viewsets.ModelViewSet):
    """CRUD for individual order items."""
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
