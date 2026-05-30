from django.urls import path
from .views import employee_details

urlpatterns = [
    path('', employee_details, name='employee_details'),
]