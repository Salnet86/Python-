from django.contrib import admin
from django.urls import path
from foto_app import views

urlpatterns = [
path('admin/', admin.site.urls),
path('', views.inserisci, name='inserisci'),
path('visualizza/', views.visualizza, name='visualizza'),
path('aggiorna/<int:id>/', views.aggiorna, name='aggiorna'),
path('cancella/<int:id>/', views.cancella, name='cancella'),
]
