from django.urls import path
from . import views

urlpatterns = [
    path('', views.employee_list, name='employee_list'),
    path('add/', views.add_employee, name='add_employee'),
    path('add-dept/', views.add_department, name='add_department'),
    path('employee/<int:pk>/', views.employee_detail, name='employee_detail'),
]