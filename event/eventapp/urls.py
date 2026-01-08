from django.contrib import admin
from django.urls import path,include
from eventapp import views

urlpatterns = [
    path('',views.index,name='index'),

    
]
