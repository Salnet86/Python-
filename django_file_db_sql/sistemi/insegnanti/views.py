from datetime import date

from django.shortcuts import render, redirect
from .models import Insegnante


def lista_insegnanti(request):
    insegnanti = Insegnante.objects.all().order_by('cognome')

    return render(
        request,
        'insegnanti/lista.html',
        {'insegnanti': insegnanti}
    )


def nuovo_insegnante(request):
    errore = None

    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        cognome = request.POST.get('cognome', '').strip()
        data_nascita_input = request.POST.get('data_nascita')

        try:
            data_nascita = date.fromisoformat(data_nascita_input)
        except (ValueError, TypeError):
            data_nascita = None

        foto = request.FILES.get('foto')

        if not nome or not cognome or not data_nascita:
            errore = "Compilare tutti i campi obbligatori."

        elif foto and (
            foto.content_type not in [
                'image/jpeg',
                'image/png',
                'image/webp'
            ]
            or foto.size > 5 * 1024 * 1024
        ):
            errore = "Caricare JPG, PNG o WEBP massimo 5 MB."

        else:
            Insegnante.objects.create(
                nome=nome,
                cognome=cognome,
                data_nascita=data_nascita,
                foto=foto
            )

            return redirect('lista_insegnanti')

    return render(
        request,
        'insegnanti/nuovo.html',
        {'errore': errore}
    )
