from django.urls import path, include

# from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers

from . import views

# router = routers.DefaultRouter()
# router.register('products', views.ProductViewSet)

router = routers.DefaultRouter()
router.register(
    'products',
    views.ProductViewSet,
    basename='products'
)
router.register(
    'carts',
    views.CartViewSet,
    basename='carts'
)
router.register(
    'orders',
    views.OrderViewset,
    basename='orders'
)
router.register(
    'promotions',
    views.PromotionViewSet,
    basename='promotions'
)

product_router = routers.NestedDefaultRouter(
    router,
    'products',
    lookup='product'
)
product_router.register(
    'reviews',
    views.ReviewViewSet,
    basename='product-reviews'
)

cart_router = routers.NestedDefaultRouter(
    router,
    'carts',
    lookup='cart'
)
cart_router.register(
    'items',
    views.CartItemViewSet,
    basename='cart-items'
)


urlpatterns = [
    path('', include(router.urls)),
    path('', include(product_router.urls)),
    path('', include(cart_router.urls)),
    path('collections/', views.collection_list),
    path('collections/<int:id>', views.Collections.as_view()),
    path('signup/', views.SignUpView.as_view()),
    path('login/', views.LoginView.as_view()),
    path('refresh/', views.RefreshTokenView.as_view()),
    path('logout/', views.LogoutView.as_view()),
    path('profile/', views.ProfileView.as_view()),
]
