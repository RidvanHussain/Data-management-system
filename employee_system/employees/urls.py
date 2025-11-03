from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('add-employee/', views.add_employee, name='add_employee'),
    path('view-employees/', views.EmployeeListView.as_view(), name='view_employees'),
    path('update-employee/<int:pk>/', views.update_employee, name='update_employee'),
    path('remove-employee/<int:pk>/', views.remove_employee, name='remove_employee'),
]