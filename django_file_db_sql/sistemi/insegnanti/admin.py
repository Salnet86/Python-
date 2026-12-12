from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import Insegnante


@admin.register(Insegnante)
class InsegnanteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'cognome', 'data_nascita')
    search_fields = ('nome', 'cognome')
    list_filter = ('data_nascita',)

