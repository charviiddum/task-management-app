#backend>products>serializers.py

from rest_framework import serializers
from .models import Product, Module, Feature, Usecase


# ==========================
# Usecase Serializers
# ==========================
class UsecaseReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usecase
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        # Pop extra kwargs so DRF doesn't complain
        fields = kwargs.pop('fields', None)
        kwargs.pop('nested_fields', None)  #important fix

        super().__init__(*args, **kwargs)

        # Handle dynamic field filtering
        if fields:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

class UsecaseWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usecase
        fields = '__all__'


# ==========================
# Feature Serializers
# ==========================
class FeatureReadSerializer(serializers.ModelSerializer):
    usecases = serializers.SerializerMethodField()

    class Meta:
        model = Feature
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.nested_fields = kwargs.pop('nested_fields', {})
        fields = kwargs.pop('fields', None)
        super().__init__(*args, **kwargs)
        if fields:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

    def get_usecases(self, obj):
        usecase_fields = self.nested_fields.get('usecases', {})
        serializer = UsecaseReadSerializer(
            obj.usecases.all(),
            many=True,
            fields=usecase_fields.get('fields'),
        )
        return serializer.data


class FeatureWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = '__all__'


# ==========================
# Module Serializers
# ==========================
class ModuleReadSerializer(serializers.ModelSerializer):
    features = serializers.SerializerMethodField()

    class Meta:
        model = Module
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.nested_fields = kwargs.pop('nested_fields', {})
        fields = kwargs.pop('fields', None)
        super().__init__(*args, **kwargs)
        if fields:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

    def get_features(self, obj):
        feature_fields = self.nested_fields.get('features', {})
        serializer = FeatureReadSerializer(
            obj.features.all(),
            many=True,
            fields=feature_fields.get('fields'),
            nested_fields=feature_fields.get('nested_fields', {})
        )
        return serializer.data


class ModuleWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Module
        fields = '__all__'


# ==========================
# Product Serializers
# ==========================
class ProductReadSerializer(serializers.ModelSerializer):
    modules = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.nested_fields = kwargs.pop('nested_fields', {})
        fields = kwargs.pop('fields', None)
        super().__init__(*args, **kwargs)
        if fields:
            allowed = set(fields)
            existing = set(self.fields)
            for field_name in existing - allowed:
                self.fields.pop(field_name)

    def get_modules(self, obj):
        module_fields = self.nested_fields.get('modules', {})
        serializer = ModuleReadSerializer(
            obj.modules.all(),
            many=True,
            fields=module_fields.get('fields'),
            nested_fields=module_fields.get('nested_fields', {})
        )
        return serializer.data


class ProductWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
