from django.urls import path
from .views import SignUpView, SignUpSuccessView, login_view
from django.contrib.auth import views as auth_views

app_name = 'accounts'

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('signup_success/', SignUpSuccessView.as_view(), name='signup_success'),

    # Use YOUR own login view (supports next=)
    path('login/', login_view, name='login'),

    # Logout stays default
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
