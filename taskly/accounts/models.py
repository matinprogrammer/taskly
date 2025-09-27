from django.contrib.auth import get_user_model
from django.core.validators import MaxLengthValidator, MinLengthValidator
from django.db import models


User = get_user_model()

# ------------------------------------ Address ------------------------------------#

class Country(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class State(models.Model):
    code = models.SmallIntegerField()
    country = models.ForeignKey(Country, on_delete=models.PROTECT, related_name='states')
    name = models.CharField(max_length=255)

    class Meta:
        unique_together = ('country', 'name')

    def __str__(self):
        return self.name


class City(models.Model):
    code = models.IntegerField()
    state = models.ForeignKey(State, on_delete=models.PROTECT, related_name='cities')
    name = models.CharField(max_length=255)

    class Meta:
        unique_together = ('state', 'name')

    def __str__(self):
        return self.name


class Address(models.Model):
    city = models.ForeignKey(City, on_delete=models.PROTECT, related_name='addresses')
    street = models.CharField(max_length=255)
    address = models.TextField()
    post_code = models.CharField(max_length=10, validators=[MinLengthValidator(10), MaxLengthValidator(10)])

    def __str__(self):
        return f"{self.city.name}-{self.street}-{self.post_code}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)

    address = models.ForeignKey(Address, on_delete=models.CASCADE, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

