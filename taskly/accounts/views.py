from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.views import View
from django.contrib import messages
from django.conf import settings

from accounts.forms import LoginForm


User = get_user_model()


class UserLoginView(View):
    template_name = "accounts/login.html"
    form_class = LoginForm

    def get(self, request):
        context = {
            "login_form": self.form_class(),
        }
        return render(request, self.template_name, context=context)

    def post(self, request):
        login_form = self.form_class(data=request.POST)
        if login_form.is_valid():
            phone_number = login_form.cleaned_data.get("phone_number")
            password = login_form.cleaned_data.get("password")

            user = authenticate(request, phone_number=phone_number, password=password)

            if user is not None:
                login(request, user)
                return redirect(settings.LOGIN_REDIRECT_URL)
            else:
                messages.error(request, "Invalid phone number or password.", "danger")

        context = {
            "login_form": login_form
        }
        return render(request, self.template_name, context=context)


class UserLogoutView(View):
    template_name = "accounts/logout.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        logout(request)
        return redirect("accounts:login")
