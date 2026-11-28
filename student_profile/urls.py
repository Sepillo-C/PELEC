from django.urls import path
from . import views

app_name = 'student_profile'

urlpatterns = [
    path('', views.student_list, name='student_list'),
]