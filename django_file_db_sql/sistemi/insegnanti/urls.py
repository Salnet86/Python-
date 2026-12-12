
from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_insegnanti, name='lista_insegnanti'),
    path('nuovo/', views.nuovo_insegnante, name='nuovo_insegnante'),
]

