from django.contrib import admin
from .models import Department, Designation

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    
    list_display = (
        'id',
        'name',
        'code',
        'is_active',
        'created_at'
    )
    
    search_fields = ('name', 'code')
    list_filter = ('is_active',)
    
@admin.register(Designation)
class DesignationAdmin(admin.ModelAdmin):
    
    list_display = (
        'id',
        'title',
        'department',
        'is_active'
    )
    
    search_fields = ('title', 'department_name')
    list_filter = ('department', 'is_active')

