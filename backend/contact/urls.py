from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_enquiry, name='submit_enquiry'),
    path('temporary-create-admin/', views.temporary_create_admin, name='temporary_create_admin'),
]
