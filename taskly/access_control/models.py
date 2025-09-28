from mptt import models as mptt_models
from django_jalali.db import models as jmodels

from django.db import models
from django.contrib.auth.models import AbstractBaseUser
from django.contrib.auth.base_user import BaseUserManager
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.urls import reverse

from access_control.permissions import PermissionTag
from access_control.managers import UserManager


# ------------------------------------ permission ------------------------------------#

class Permission(models.Model):
    code = models.CharField(max_length=255, unique=True)
    action_tag = models.CharField(
        max_length=50,
        choices=[(tag.value, tag.name.title()) for tag in PermissionTag.ACTIONS],
        default=PermissionTag.NULL
    )
    area_tag = models.CharField(
        max_length=50,
        choices=[(tag.value, tag.name.title()) for tag in PermissionTag.AREA],
        default=PermissionTag.NULL
    )
    app_tag = models.CharField(
        max_length=50,
        choices=[(tag.value, tag.name.title()) for tag in PermissionTag.APP],
        default=PermissionTag.NULL
    )
    description = models.TextField()
    display_name = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.code}"

    def __repr__(self):
        return f"<{type(self).__qualname__} {self.code} ({self.action_tag}, {self.area_tag}, {self.app_tag})>"


class GroupPermission(models.Model):
    name = models.CharField(max_length=255, unique=True)
    permissions = models.ManyToManyField(Permission, related_name='permission_groups')

    def __str__(self):
        permissions = self.permissions.all()
        codes = [permission.code for permission in permissions]
        return f"{self.name}: {', '.join(codes)}"

    def __repr__(self):
        return f"<{type(self).__qualname__} {self.name} ({self.permissions})>"


# ------------------------------------ permission abstract ------------------------------------#

class PermissionIntermediate(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    expired_time = jmodels.jDateTimeField(null=True, blank=True)

    class Meta:
        abstract = True

# ------------------------------------ permission user ------------------------------------#

class UserPermissionIntermediate(PermissionIntermediate):
    user = models.ForeignKey("User", on_delete=models.CASCADE, db_index=True)

    class Meta:
        abstract = True


class UserPermission(UserPermissionIntermediate):
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, db_index=True)

    class Meta:
            unique_together = ('user', 'permission')

    def __str__(self):
        return f"{self.user}-{self.permission}"

    def __repr__(self):
        return f"<{type(self).__qualname__} {self.user} ({self.permission})>"


class UserGroupPermission(UserPermissionIntermediate):
    permission_group = models.ForeignKey(GroupPermission, on_delete=models.CASCADE, db_index=True)

    class Meta:
        unique_together = ('user', 'permission_group')

    def __str__(self):
        return f"{self.user}-{self.permission_group}"

    def __repr__(self):
        return f"<{type(self).__qualname__} {self.user} ({self.permission_group})>"

# ------------------------------------ permission department ------------------------------------#

class DepartmentPermissionIntermediate(PermissionIntermediate):
    department = models.ForeignKey("Department", on_delete=models.CASCADE, db_index=True)

    class Meta:
        abstract = True


class DepartmentPermission(DepartmentPermissionIntermediate):
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, db_index=True)

    class Meta:
        unique_together = ('department', 'permission')

    def __str__(self):
        return f"{self.department}-{self.permission}"

    def __repr__(self):
        return f"<{type(self).__qualname__} {self.department} ({self.permission})>"

class DepartmentGroupPermission(DepartmentPermissionIntermediate):
    permission_group = models.ForeignKey(GroupPermission, on_delete=models.CASCADE, db_index=True)

    class Meta:
        unique_together = ('department', 'permission_group')

    def __str__(self):
        return f"{self.department}-{self.permission_group}"

    def __repr__(self):
        return f"<{type(self).__qualname__} {self.department} ({self.permission_group})>"

# ------------------------------------ department ------------------------------------#

class Department(mptt_models.MPTTModel):
    name = models.CharField(max_length=255, unique=True)
    manager = models.OneToOneField(
        "User", on_delete=models.SET_NULL, null=True, blank=True, related_name="own_department"
    )
    parent = mptt_models.TreeForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True, related_name='children'
    )

    custom_permissions = models.ManyToManyField(
        Permission,
        through=DepartmentPermission,
        related_name='department'
    )
    group_permissions = models.ManyToManyField(
        GroupPermission,
        through=DepartmentGroupPermission,
        related_name='department'
    )

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return (f"<{type(self).__qualname__} ("
                f"{self.name}, {self.manager}, {self.parent}, {self.custom_permissions.all()},"
                f" {self.group_permissions.all()}"
                f")>")

# ------------------------------------ User ------------------------------------#
class PasswordData(models.Model):
    user = models.OneToOneField("User", on_delete=models.CASCADE, primary_key=True, related_name="password_data")
    password_expired_time = jmodels.jDateTimeField(null=True, blank=True)
    password_is_dedicate = models.BooleanField(default=False)
    password_must_change = models.BooleanField(default=False)


class DepartmentData(models.Model):
    user = models.OneToOneField("User", on_delete=models.CASCADE, primary_key=True, related_name="department_data")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    expired_date = jmodels.jDateTimeField(null=True, blank=True)


class User(AbstractBaseUser):
    phone_number = models.CharField(
        max_length=11,
        validators=[
            MinLengthValidator(11),
            MaxLengthValidator(11)
        ],
        unique=True,
    )
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, db_index=True, related_name='users', null=True, blank=True
    )

    is_active = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_delete = models.BooleanField(default=False)
    is_dismissal = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    custom_permissions = models.ManyToManyField(
        Permission,
        through=UserPermission,
        related_name='users',
    )
    group_permissions = models.ManyToManyField(
        GroupPermission,
        through=UserGroupPermission,
        related_name='users'
    )

    objects = UserManager()
    all_users = BaseUserManager()

    USERNAME_FIELD = 'phone_number'

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["phone_number"],
                condition=models.Q(is_delete=False),
                name="unique_phone_number_active"
            )
        ]

    @property
    def is_staff(self):
        return self.is_admin

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return self.is_admin

    def __str__(self):
        return f"{self.phone_number}"

    def __repr__(self):
        status = []
        if self.is_admin:
            status.append('admin')
        if self.is_delete:
            status.append('delete')
        if self.is_dismissal:
            status.append('dismissal')
        if self.is_active:
            status.append('active')
        return f"<{type(self).__qualname__} {self.phone_number} ({', '.join(status)})>"

    def get_absolute_url(self):
        return reverse("accounts:detail", args=[str(self.phone_number)])
