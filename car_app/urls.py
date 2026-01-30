from django.urls import path
from .views import AllCars

urlpatterns = [
    path('', AllCars.as_view(), name='all_cars'),
]