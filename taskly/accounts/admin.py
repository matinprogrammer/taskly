from django.contrib import admin

from accounts.models import Country, State, City, Address, Profile


admin.site.register(Country)
admin.site.register(State)
admin.site.register(City)
admin.site.register(Address)
admin.site.register(Profile)
