from django.urls import path
from . import views

urlpatterns = [
    path('call/', views.make_call),
    path('ivr/', views.ivr),
    path('ivr/handle/', views.ivr_handle),
]
