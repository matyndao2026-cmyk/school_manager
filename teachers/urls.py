from django.urls import path
from . import views

app_name = 'teachers'

urlpatterns = [
    path('', views.teacher_list, name='teacher_list'),
    path('new/', views.teacher_create, name='create'),
    path('<int:id>/edit/', views.teacher_update, name='update'),
    path('<int:id>/delete/', views.teacher_delete, name='delete'),
    path('courses/', views.course_list, name='course_list'),
]