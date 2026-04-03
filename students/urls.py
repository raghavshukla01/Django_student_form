from django.contrib import admin
from django.urls import path
from students import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('form/', views.student_form, name='form'),
    path('display/', views.display, name='display'),
]