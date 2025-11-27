from django.shortcuts import render, redirect
from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm

from .forms import CustomUserCreationForm


# ----------------------------------------------------------
# SIGNUP VIEW (Class-Based)
# Supports auto-login + next page redirect
# ----------------------------------------------------------
class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy('accounts:signup_success')

    def form_valid(self, form):
        # Save new user
        user = form.save()

        # Auto-login user
        login(self.request, user)

        # If ?next=/music/ exists, go there
        next_url = self.request.GET.get("next")
        if next_url:
            return redirect(next_url)

        # Otherwise go to signup_success.html
        return super().form_valid(form)


class SignUpSuccessView(TemplateView):
    template_name = "signup_success.html"



# ----------------------------------------------------------
# LOGIN VIEW (Function-Based)
# Supports ?next=/music/ redirect
# ----------------------------------------------------------
def login_view(request):
    # capture next URL (if exists)
    next_url = request.GET.get("next")

    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # If ?next=/xxx exists → redirect there
            if next_url:
                return redirect(next_url)

            # Otherwise → home page
            return redirect('/')

    else:
        form = AuthenticationForm()

    # Pass next into template
    return render(request, "login.html", {"form": form, "next": next_url})
