from django .urls import path
from . import views

urlpatterns=[
    path('',views.employees_list,name='employees_list'),
    path('details/',views.employees_details),
    path('create/',views.employee_create)

]