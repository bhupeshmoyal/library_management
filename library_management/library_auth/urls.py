from . import views
from django.urls import path

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
     path('api/register/', views.register_api, name='register_api'),  # ← NEW API ENDPOINT
]
