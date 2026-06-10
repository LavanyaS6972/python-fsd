
from django.urls import path

from . import views

urlpatterns = [

    path('',views.user_login,name='login'),

    path(
        'employees/',
        views.employee_list,
        name='employee_list'
    ),

    path(
        'add/',
        views.employee_add,
        name='employee_add'
    ),

    path(
        'edit/<int:id>/',
        views.employee_edit,
        name='employee_edit'
    ),

    path(
        'delete/<int:id>/',
        views.employee_delete,
        name='employee_delete'
    ),

    path(
        'logout/',
        views.user_logout,
        name='logout'
    ),
]