from django.urls import path
from .views import private_access_view

urlpatterns = [
    path('', private_access_view, name='private_access'),
]
