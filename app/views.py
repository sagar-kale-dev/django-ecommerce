from django.shortcuts import get_object_or_404
from django.db.models.aggregates import Count
from django.db import transaction
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError, PermissionDenied

from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from rest_framework.generics import RetrieveUpdateAPIView
from rest_framework import status
from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin, DestroyModelMixin, UpdateModelMixin
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.decorators import api_view, permission_classes

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework_simplejwt.exceptions import TokenError

from .models import Product, Collection, Review, Cart, CartItem, Customer, Order, OrderItem, Promotion
from .serializers import PromotionSerializer, UpdateOrderSerializer, CreateOrderSerializer, OrderSerializer, CustomerProfileSerializer, LoginSerializer, SignupSerializer, AddCartItemSerializer, UpdateCartItemSerializer, CartItemSerializer, ProductSerializer, CollectionSerializer, ReviewSerializer, CartSerializer
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiResponse, OpenApiExample, OpenApiParameter
from .permissions import IsAdminOrReadOnly, IsAdminOrRetrieveOnly, IsStaffForPatch

from common.responses import APIResponse

import logging

logger = logging.getLogger(__name__)

User = get_user_model()


@extend_schema_view(
    list=extend_schema(exclude=True, tags=[
                       'Products'], summary='List products'),
    retrieve=extend_schema(tags=['Products'], summary='Retrieve a product'),
    create=extend_schema(exclude=True, tags=[
                         'Products'], summary='Create a product'),
    update=extend_schema(exclude=True, tags=[
                         'Products'], summary='Update a product'),
    partial_update=extend_schema(
        exclude=True, tags=['Products'], summary='Partially update a product'),
    destroy=extend_schema(exclude=True, tags=[
                          'Products'], summary='Delete a product'),
)
class ProductViewSet(ModelViewSet):
    permission_classes = [IsAdminOrReadOnly]
    queryset = Product.objects.select_related('collection').all()
    serializer_class = ProductSerializer


@extend_schema_view(
    list=extend_schema(tags=['Reviews'], summary='List product reviews'),
    retrieve=extend_schema(
        tags=['Reviews'], summary='Retrieve a product review'),
    create=extend_schema(tags=['Reviews'], summary='Create a product review'),
    update=extend_schema(tags=['Reviews'], summary='Update a product review'),
    partial_update=extend_schema(
        tags=['Reviews'], summary='Partially update a product review'),
    destroy=extend_schema(tags=['Reviews'], summary='Delete a product review'),
)
class ReviewViewSet(ModelViewSet):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(product_id=self.kwargs['product_pk'])

    def get_serializer_context(self):
        return {'product_id': self.kwargs['product_pk']}


@extend_schema(
    tags=['Collections'],
    summary='List collections',
    responses={200: CollectionSerializer(many=True)},
)
@api_view(['GET', 'POST'])
@permission_classes([IsAdminUser])
def collection_list(request):
    if request.method == 'GET':
        queryset = Collection.objects.annotate(
            product_count=Count('products')).all()
        serializer = CollectionSerializer(queryset, many=True)
        return APIResponse.success(data=serializer.data)
    elif request.method == 'POST':
        serializer = CollectionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return APIResponse.created(data=serializer.data)


@extend_schema(exclude=True)
class Collections(APIView):
    permission_classes = [IsAdminUser]

    def get_collection(self, id):
        return get_object_or_404(Collection, pk=id)

    def get(self, request, id):
        collection = self.get_collection(id)
        serializer = CollectionSerializer(collection)
        return APIResponse.success(data=serializer.data)

    def put(self, request, id):
        collection = self.get_collection(id)
        serializer = CollectionSerializer(collection, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return APIResponse.success(data=serializer.data, message="Collectio updated successfully")

    def patch(self, request, id):
        collection = self.get_collection(id)
        serializer = CollectionSerializer(
            collection, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return APIResponse.success(data=serializer.data, message="Collectio updated successfully")

    def delete(self, request, id):
        collection = self.get_collection(id)
        if collection.products.count() > 0:
            return APIResponse.error(message="Can not delete. Collection is associated with product", status_code=status.HTTP_405_METHOD_NOT_ALLOWED)
        collection.delete()
        return APIResponse.deleted(message="Collection deleted successfully")


@extend_schema_view(
    list=extend_schema(tags=['Promotions'], summary='List promotions'),
    retrieve=extend_schema(exclude=True, tags=['Promotions'],
                           summary='Retrieve a promotion'),
    create=extend_schema(exclude=True, tags=[
                         'Promotions'], summary='Create a promotion'),
    destroy=extend_schema(exclude=True, tags=[
                          'Promotions'], summary='Delete a promotion'),
    update=extend_schema(exclude=True, tags=[
                         'Promotions'], summary='Update a promotion'),
    partial_update=extend_schema(
        exclude=True, tags=['Promotions'], summary='Partially update a promotion'),
)
class PromotionViewSet(ModelViewSet):
    permission_classes = [IsAdminOrRetrieveOnly]
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer


@extend_schema_view(
    list=extend_schema(tags=['Carts'], summary='List carts'),
    retrieve=extend_schema(tags=['Carts'], summary='Retrieve a cart'),
    create=extend_schema(tags=['Carts'], summary='Create a cart'),
    destroy=extend_schema(tags=['Carts'], summary='Delete a cart'),
)
class CartViewSet(DestroyModelMixin, RetrieveModelMixin, CreateModelMixin, GenericViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

    def get_queryset(self):
        return Cart.objects.filter(
            customer__user=self.request.user
        )

    def perform_create(self, serializer):
        customer = Customer.objects.get(user=self.request.user)
        serializer.save(customer=customer)


@extend_schema_view(
    list=extend_schema(tags=['Cart Items'], summary='List cart items'),
    retrieve=extend_schema(tags=['Cart Items'],
                           summary='Retrieve a cart item'),
    create=extend_schema(tags=['Cart Items'], summary='Add a cart item',
                         request=AddCartItemSerializer, responses=CartItemSerializer),
    update=extend_schema(tags=['Cart Items'], summary='Update a cart item',
                         request=UpdateCartItemSerializer, responses=CartItemSerializer),
    partial_update=extend_schema(tags=['Cart Items'], summary='Partially update a cart item',
                                 request=UpdateCartItemSerializer, responses=CartItemSerializer),
    destroy=extend_schema(tags=['Cart Items'], summary='Remove a cart item'),
)
class CartItemViewSet(ModelViewSet):
    http_method_names = ['get', 'post', 'patch', 'delete']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return AddCartItemSerializer
        elif self.request.method == 'PATCH':
            return UpdateCartItemSerializer
        return CartItemSerializer

    def get_serializer_context(self):
        return {'cart_id': self.kwargs['cart_pk']}

    def get_queryset(self):
        return CartItem.objects.filter(cart_id=self.kwargs['cart_pk'], cart__customer__user=self.request.user).select_related('product')

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cart = Cart.objects.filter(
            pk=self.kwargs['cart_pk'],
            customer__user=request.user
        ).first()

        if not cart:
            raise PermissionDenied(
                "You cannot access this cart."
            )

        product_id = serializer.validated_data['product_id']
        quantity = serializer.validated_data['quantity']

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product_id=product_id,
            defaults={'quantity': quantity}
        )

        if not created:
            cart_item.quantity += quantity
            cart_item.save(update_fields=['quantity'])

        response_serializer = CartItemSerializer(cart_item)

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )


@extend_schema_view(
    post=extend_schema(tags=['Authentication'], summary='Sign up', request=SignupSerializer, responses={200: OpenApiResponse(
        description='User created successfully'), 400: OpenApiResponse(description='Invalid or duplicate data')}),
)
class SignUpView(APIView):
    permission_classes = [AllowAny]

    @transaction.atomic
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        if User.objects.filter(email__iexact=serializer.data['email']).exists():
            return APIResponse.error(
                message="Please user differnt email id",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=serializer.validated_data['email'],
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
            first_name=serializer.validated_data['first_name'],
            last_name=serializer.validated_data['last_name']
        )

        customer = Customer.objects.create(
            user=user,
            phone=serializer.validated_data['phone'],
            birth_date=serializer.validated_data['birth_date']
        )

        return APIResponse.created(
            data={
                'user_id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'phone': customer.phone,
                'birth_date': customer.birth_date
            },
            message="User created successfully"
        )


@extend_schema_view(
    post=extend_schema(
        tags=['Authentication'],
        summary='Log in',
        request=LoginSerializer,
        examples=[
            OpenApiExample(
                'Login example',
                value={
                    'email': 'john.doe@example.com',
                    'password': 'SecurePass123!',
                },
                request_only=True,
            ),
        ],
        responses={
            200: OpenApiResponse(description='JWT access and refresh tokens'),
            401: OpenApiResponse(description='Invalid credentials'),
            403: OpenApiResponse(description='Account disabled'),
        },
    ),
)
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        logger.info("User login request initiated")
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            user = User.objects.get(
                email__iexact=serializer.validated_data['email'])
        except User.DoesNotExist:
            return APIResponse.error(
                message="Invalid email or password",
                status_code=status.HTTP_401_UNAUTHORIZED
            )

        if not user.check_password(serializer.validated_data['password']):
            return APIResponse.error(
                message="Invalid email or password",
                status_code=status.HTTP_401_UNAUTHORIZED
            )
        logger.info("User exists")
        if not user.is_active:
            return APIResponse.error(
                message="Account is disabled",
                status_code=status.HTTP_403_FORBIDDEN
            )
        logger.info("User is active")
        refresh = RefreshToken.for_user(user)
        logger.info("User refresh token generated")
        return APIResponse.success(
            data={
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            },
            message="Login successful"
        )


@extend_schema_view(
    post=extend_schema(tags=['Authentication'], summary='Refresh access token',
                       request=TokenRefreshSerializer, responses=TokenRefreshSerializer),
)
class RefreshTokenView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return APIResponse.created(data=serializer.validated_data)


@extend_schema_view(
    post=extend_schema(tags=['Authentication'], summary='Log out and blacklist refresh token',
                       request={'application/json': {'type': 'object', 'properties': {
                           'refresh': {'type': 'string'}}, 'required': ['refresh']}},
                       responses={200: OpenApiResponse(description='Logout successful'),
                                  400: OpenApiResponse(description='Refresh token required'),
                                  401: OpenApiResponse(description='Invalid or expired refresh token')},
                       ),
)
class LogoutView(APIView):

    def post(self, request):

        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return APIResponse.error(
                message="Refresh token required",
                status_code=status.HTTP_400_BAD_REQUEST
            )
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            return APIResponse.error(
                message="Invalid or expired refresh token",
                status_code=status.HTTP_400_BAD_REQUEST
            )
        return APIResponse.success(
            message="Logout successful",
            status_code=status.HTTP_200_OK
        )


class ProfileView(RetrieveUpdateAPIView):
    serializer_class = CustomerProfileSerializer

    @extend_schema(
        tags=['Profile'],
        summary='Retrieve the authenticated customer profile',
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @extend_schema(
        tags=['Profile'],
        summary='Replace the authenticated customer profile',
    )
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    @extend_schema(
        tags=['Profile'],
        summary='Partially update the authenticated customer profile',
    )
    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def get_object(self):
        return Customer.objects.get(user=self.request.user)

    def update(self, request, *args, **kwargs):
        """
        Update customer and associated user details.
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=partial
        )
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            user_data = serializer.validated_data.pop('user', {})

            for attr, value in serializer.validated_data.items():
                setattr(instance, attr, value)
            instance.save()

            user = instance.user
            for attr, value in user_data.items():
                setattr(user, attr, value)

            if user_data:
                user.save()

        return APIResponse.success(data=serializer.data)


@extend_schema_view(
    list=extend_schema(tags=['Orders'], summary='List orders'),
    retrieve=extend_schema(tags=['Orders'], summary='Retrieve an order'),
    create=extend_schema(
        tags=['Orders'],
        summary='Create an order',
        request=CreateOrderSerializer,
        responses={201: OrderSerializer},
    ),
    partial_update=extend_schema(tags=['Orders'], summary='Update order payment status',
                                 request=UpdateOrderSerializer, responses=OrderSerializer),
)
class OrderViewset(ListModelMixin, CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, GenericViewSet):
    http_method_names = ['get', 'post', 'patch', 'options', 'head']
    permission_classes = [IsStaffForPatch]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateOrderSerializer
        elif self.request.method == 'PATCH':
            return UpdateOrderSerializer
        return OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(customer__user=self.request.user).all()

    def create(self, request, *args, **kwargs):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cart_id = serializer.validated_data['cart_id']

        with transaction.atomic():
            cart = Cart.objects.select_for_update().filter(
                pk=cart_id,
                customer__user=request.user
            ).first()

            if not cart:
                raise ValidationError({
                    'cart_id': 'No cart with the given ID was found.'
                })

            cart_items = list(
                CartItem.objects.filter(
                    cart=cart
                ).select_related('product')
            )

            if not cart_items:
                raise ValidationError({
                    'cart_id': 'The cart is empty.'
                })

            customer = Customer.objects.get(user=request.user)

            order = Order.objects.create(customer=customer)

            order_items = [
                OrderItem(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    unit_price=item.product.unit_price
                )
                for item in cart_items
            ]

            OrderItem.objects.bulk_create(order_items)

            cart.delete()

        response_serializer = OrderSerializer(order)

        return APIResponse.created(
            data=response_serializer.data
        )
