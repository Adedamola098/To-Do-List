from django.urls import path
from . import views

urlpatterns = [
    path('', views.to_do_list, name='home'), 
    path('edit/<int:id>/', views.edit_task, name='edit_task'),
    path('delete/<int:id>/', views.delete_task, name='delete_task')  
]