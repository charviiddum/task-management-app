# employees/views.py

from django.shortcuts import render
from rest_framework import viewsets
from .models import Employee
from .serializers import EmployeeReadSerializer, EmployeeWriteSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return EmployeeReadSerializer
        return EmployeeWriteSerializer

    def get_serializer(self, *args, **kwargs):
        """
        Add support for ?view=1,2,3,4 filtering fields
        """
        serializer_class = self.get_serializer_class()

        # Only pass `fields` for the read serializer
        if serializer_class == EmployeeReadSerializer:
            view_type = self.request.query_params.get('view', '1')

            # Default view = only employee name
            fields = ['e_name']

            if view_type == '2':
                fields = ['e_name', 'role']
            elif view_type == '3':
                fields = ['e_name', 'role', 'efficiency']
            elif view_type == '4':
                fields = [
                    'eid',
                    'e_name',
                    'role',
                    'email',
                    'team',
                    'joined_on',
                    'reporting_to',
                    'efficiency'
                ]

            kwargs['fields'] = fields

        return serializer_class(*args, **kwargs)
