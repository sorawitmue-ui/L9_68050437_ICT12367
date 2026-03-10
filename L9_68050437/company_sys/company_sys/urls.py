from django.contrib import admin
from django.urls import path
from services import views

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', views.index),          # หน้าแรก
    path('products/', views.products),  # หน้าแคตตาล็อก
    path('feedback/', views.feedback),  # หน้า feedback

]