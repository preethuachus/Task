from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),

    path('register/student/', views.register_student, name='register_student'),
    path('register/staff/', views.register_staff, name='register_staff'),
    path('register/admin/', views.register_admin, name='register_admin'),

    path('login/', views.login_view, name='login_view'),

    path('admin-dashboard/', views.admin, name='admin'),
    path('student-dashboard/', views.student, name='student'),
    path('staff-dashboard/', views.staff, name='staff'),
]