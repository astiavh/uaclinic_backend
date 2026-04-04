from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

class UserAdmin(BaseUserAdmin):
    # 1. Fields to show in the main table list
    list_display = (
        'username', 'email', 'first_name', 'last_name', 
        'role', 'course', 'year', 'is_staff'
    )
    
    # 2. Sidebar filters
    list_filter = ('role', 'course', 'year', 'is_staff', 'is_superuser')

    # 3. Fields for the EDIT User page
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Clinic Profile', {
            'fields': (
                'role', 'sex', 'date_of_birth', 'contact_number', 'address'
            )
        }),
        ('Academic Info', {
            'fields': (
                'course', 'year', 'section'
            )
        }),
    )

    # 4. Fields for the CREATE User page
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Personal Details', {
            'fields': (
                'first_name', 'last_name', 'email', 'role', 
                'sex', 'date_of_birth', 'contact_number', 'address',
                'course', 'year', 'section'
            )
        }),
    )

admin.site.register(User, UserAdmin)