#backend>products>views.py
from django.shortcuts import render
from rest_framework import viewsets
from .models import Product, Module, Feature, Usecase
from .serializers import (
    ProductReadSerializer, ProductWriteSerializer,
    ModuleReadSerializer, ModuleWriteSerializer,
    FeatureReadSerializer, FeatureWriteSerializer,
    UsecaseReadSerializer, UsecaseWriteSerializer
)


# ========================
# Product ViewSet
# ========================
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()

    def get_serializer_class(self):
        return ProductReadSerializer if self.action in ['list', 'retrieve'] else ProductWriteSerializer

    def get_serializer(self, *args, **kwargs):
        serializer_class = self.get_serializer_class()

        if serializer_class is ProductReadSerializer:
            view_type = self.request.query_params.get('view', '1')
            fields, nested_fields = self.get_view_fields(view_type)
            kwargs['fields'] = fields
            kwargs['nested_fields'] = nested_fields

        return serializer_class(*args, **kwargs, context=self.get_serializer_context())

    def get_view_fields(self, view_type):
        if view_type == '1':
            return ['p_name'], {}
        elif view_type == '2':
            return ['p_name', 'p_type', 'progress', 'priority'], {}
        elif view_type == '3':
            return ['p_name', 'p_type', 'progress', 'priority', 'end_date'], {}
        elif view_type == '4':
            return (
                ['p_name', 'p_type', 'progress', 'lead', 'start_date', 'end_date',
                 'priority', 'p_description', 'modules'],
                {
                    'modules': {
                        'fields': ['m_name', 'features'],
                        'nested_fields': {
                            'features': {
                                'fields': ['f_name', 'usecases'],
                                'nested_fields': {
                                    'usecases': {'fields': ['u_name', 'u_progress']}
                                }
                            }
                        }
                    }
                }
            )
        return None, {}


# ========================
# Module ViewSet
# ========================
class ModuleViewSet(viewsets.ModelViewSet):
    queryset = Module.objects.all()

    def get_serializer_class(self):
        return ModuleReadSerializer if self.action in ['list', 'retrieve'] else ModuleWriteSerializer

    def get_serializer(self, *args, **kwargs):
        serializer_class = self.get_serializer_class()

        if serializer_class is ModuleReadSerializer:
            view_type = self.request.query_params.get('view', '1')
            fields, nested_fields = self.get_view_fields(view_type)
            kwargs['fields'] = fields
            kwargs['nested_fields'] = nested_fields

        return serializer_class(*args, **kwargs, context=self.get_serializer_context())

    def get_view_fields(self, view_type):
        if view_type == '1':
            return ['m_name'], {}
        elif view_type == '2':
            return ['m_name', 'm_progress'], {}
        elif view_type == '3':
            return ['m_name', 'm_progress', 'product'], {}
        elif view_type == '4':
            return (
                ['m_name', 'm_progress', 'features'],
                {
                    'features': {
                        'fields': ['f_name', 'f_progress', 'usecases'],
                        'nested_fields': {
                            'usecases': {'fields': ['u_name', 'u_progress']}
                        }
                    }
                }
            )
        return None, {}


# ========================
# Feature ViewSet
# ========================
class FeatureViewSet(viewsets.ModelViewSet):
    queryset = Feature.objects.all()

    def get_serializer_class(self):
        return FeatureReadSerializer if self.action in ['list', 'retrieve'] else FeatureWriteSerializer

    def get_serializer(self, *args, **kwargs):
        serializer_class = self.get_serializer_class()

        if serializer_class is FeatureReadSerializer:
            view_type = self.request.query_params.get('view', '1')
            fields, nested_fields = self.get_view_fields(view_type)
            kwargs['fields'] = fields
            kwargs['nested_fields'] = nested_fields

        return serializer_class(*args, **kwargs, context=self.get_serializer_context())

    def get_view_fields(self, view_type):
        if view_type == '1':
            return ['f_name'], {}
        elif view_type == '2':
            return ['f_name', 'f_progress'], {}
        elif view_type == '3':
            return ['f_name', 'f_progress', 'module'], {}
        elif view_type == '4':
            return (
                ['f_name', 'f_progress', 'usecases'],
                {
                    'usecases': {'fields': ['u_name', 'u_progress']}
                }
            )
        return None, {}


# ========================
# Usecase ViewSet
# ========================
class UsecaseViewSet(viewsets.ModelViewSet):
    queryset = Usecase.objects.all()

    def get_serializer_class(self):
        return UsecaseReadSerializer if self.action in ['list', 'retrieve'] else UsecaseWriteSerializer

    def get_serializer(self, *args, **kwargs):
        serializer_class = self.get_serializer_class()

        if serializer_class is UsecaseReadSerializer:
            view_type = self.request.query_params.get('view', '1')
            fields, nested_fields = self.get_view_fields(view_type)
            kwargs['fields'] = fields
            kwargs['nested_fields'] = nested_fields

        return serializer_class(*args, **kwargs, context=self.get_serializer_context())

    def get_view_fields(self, view_type):
        if view_type == '1':
            return ['u_name'], {}
        elif view_type == '2':
            return ['u_name', 'u_progress'], {}
        elif view_type == '3':
            return ['u_name', 'u_progress', 'feature'], {}
        elif view_type == '4':
            return ['u_name', 'u_progress', 'feature'], {}
        return None, {}
