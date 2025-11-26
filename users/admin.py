from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'last_name', 'first_name','is_staff', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    fieldsets = (
    (_('Account Info'),{
        "fields": ('username','password'),
    }),
    (_("Personal Info"),{
        "fields": ('first_name', 'last_name', 'email'),
    }),
    (_("Permissions"),{
        "fields": (
            "is_active",
            "is_staff",
            "is_superuser",
            "groups",
            "user_permissions",
        ),
    }),
    (_("Important Dates"),{
        "fields": (
            "date_joined",
            "last_login",
        ),
    }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "username",
                "email",
                "password1",
                "password2",
                "is_staff",
                "is_active",
            ),
        }),
    )

    readonly_fields = ('date_joined', 'last_login')