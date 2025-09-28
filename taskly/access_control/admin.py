from django.contrib import admin

from access_control.models import (
    Permission, GroupPermission, PasswordData, DepartmentData, UserPermission, UserGroupPermission, User, Department,
    DepartmentPermission, DepartmentGroupPermission,
)

class CustomPermissionAdmin(admin.ModelAdmin):
    list_display = ("code", "area_tag", "action_tag", "app_tag", "display_name", "description")


class UserPermissionInline(admin.TabularInline):
    model = UserPermission
    extra = 1


class UserGroupPermissionInline(admin.TabularInline):
    model = UserGroupPermission
    extra = 1


class UserPasswordDataInline(admin.TabularInline):
    model = PasswordData


class UserDepartmentDataInline(admin.TabularInline):
    model = DepartmentData


class UserAdmin(admin.ModelAdmin):
    inlines = [UserPermissionInline, UserGroupPermissionInline, UserPasswordDataInline, UserDepartmentDataInline]

    list_display = ("phone_number", "department", "is_active", "is_admin", "is_delete")
    list_filter = ("department", "is_admin", "is_active")
    sortable_by = ("is_admin", "department", "is_active")
    search_fields = ('phone_number',)
    readonly_fields = ('created_at', 'updated_at', "password", "last_login")

    fieldsets = (
        (
            None, {
                'fields': (
                    'phone_number',
                    'password',
                    'department',
                )
            }
        ),
        (
            'Permissions', {
                'fields': (
                    'is_active',
                    'is_admin',
                    'is_dismissal',
                    'is_delete',
                    'last_login',
                    "created_at",
                    "updated_at"
                )
            }
        ),
    )

    def get_queryset(self, request):
        return User.all_users.all()


admin.site.register(User, UserAdmin)

admin.site.register(Department)

admin.site.register(Permission, CustomPermissionAdmin)
admin.site.register(GroupPermission)


admin.site.register(UserPermission)
admin.site.register(UserGroupPermission)

admin.site.register(DepartmentPermission)
admin.site.register(DepartmentGroupPermission)
