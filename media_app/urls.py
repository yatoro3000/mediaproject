from django.urls import path
from . import views

urlpatterns = [
    # Home Page
    path('', views.home, name='home'),

    # Music Page
    path('music/', views.music_list, name='music'),

    # Video List Page
    path('video/', views.video_list, name='video'),

    # Video Detail Page (Netflix-style)
    path('video/<int:video_id>/', views.video_detail, name='video_detail'),

    # Contact Page
    path('contact/', views.contact, name='contact'),

    # Contact Success Page
    path('contact/success/', views.contact_success, name='contact_success'),
]
