from django.urls import path
from .views import jornada_view

urlpatterns = [
    path('', jornada_view, name='jornada'),
]