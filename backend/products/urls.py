#product/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, ModuleViewSet, FeatureViewSet, UsecaseViewSet

router= DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'modules', ModuleViewSet, basename='module')
router.register(r'features', FeatureViewSet, basename='feature')
router.register(r'usecases', UsecaseViewSet, basename='usecase')


urlpatterns=[
    path('', include(router.urls)),
]