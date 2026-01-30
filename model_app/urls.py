from django.urls import path
from .views import AllModels

urlpatterns = [
    path('', AllModels.as_view(), name='all_models'),
]
