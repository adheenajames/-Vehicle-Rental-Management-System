from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_vehicle, name='add_vehicle'),

    path('view/', views.view_vehicle, name='view_vehicle'),

    path('edit/<int:id>/', views.edit_vehicle, name='edit_vehicle'),

    path('delete/<int:id>/', views.delete_vehicle, name='delete_vehicle'),

]