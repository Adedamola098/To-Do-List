from django.urls import path
from .views import pra_views

urlpatterns = [
    path('', pra_views, name='home'),
]