from django.contrib.auth.models import BaseUserManager
from django.db import DatabaseError


class UserManager(BaseUserManager):
    def get_queryset(self):
        return super().get_queryset().filter(is_delete=False)

    def create_user(self, phone_number, password, **extra_fields):
        if not phone_number:
            raise ValueError('The phone number must be set')

        user = self.model(
            phone_number=phone_number,
            **extra_fields
        )
        user.set_password(password)
        user.is_active = True

        try:
            user.save(using=self._db)
        except DatabaseError as e:
            raise

        return user

    def create_superuser(self, phone_number, password, **extra_fields):
        user = self.create_user(phone_number, password, **extra_fields)
        user.is_admin = True

        try:
            user.save(using=self._db)
        except DatabaseError as e:
            raise

        return user