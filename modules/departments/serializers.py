from rest_framework import serializers
from .models import Department, Designation

class DepartmentSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Department
        
        fields = [
            'id',
            'name',
            'code',
            'description',
            'is_active',
            'updated_at'
        ]
        
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
        
    def validate_name(self, value):
        
        value = value.strip()
        
        if not value:
            raise serializers.ValidationError(
                "Department name cannot be empty."
            )
        existing = Department.objects.filter(
            name__iexact=value
        )
        
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
            
        if existing.exists():
            raise serializers.ValidationError("Department with this name already exists.")
        return value
    
    def validate_code(self, value):
        value = value.strip().upper()
        
        if not value:
            raise serializers.ValidationError("Department code cannot be empty")
            
        existing = Department.objects.filter(code__iexact=value)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
            
        if existing.exists():
            raise serializers.ValidationError("Department code already exists.")
        return value
    

class DesignationSerializer(serializers.ModelSerializer):

    department_name = serializers.CharField(
        source='department.name',
        read_only=True
    )

    class Meta:
        model = Designation

        fields = [
            'id',
            'department',
            'department_name',
            'title',
            'description',
            'is_active',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

        # We handle duplicate validation ourselves.
        validators = []

    def validate_title(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Designation title cannot be empty."
            )

        return value

    def validate(self, attrs):

        department = attrs.get(
            'department',
            self.instance.department if self.instance else None
        )

        title = attrs.get(
            'title',
            self.instance.title if self.instance else None
        )

        if department and title:

            existing = Designation.objects.filter(
                department=department,
                title__iexact=title
            )

            if self.instance:
                existing = existing.exclude(
                    pk=self.instance.pk
                )

            if existing.exists():
                raise serializers.ValidationError({
                    'title': (
                        'This designation already exists '
                        'in the selected department.'
                    )
                })

        return attrs
