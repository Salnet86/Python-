from django.shortcuts import get_object_or_404, redirect, render
from .models import FotoBlob


def inserisci(request):
    if request.method == 'POST' and request.FILES.get('foto'):
        file_caricato = request.FILES['foto']
        FotoBlob.objects.create(dati_immagine=file_caricato.read())
        return redirect('visualizza')
    return render(request, 'inserisci.html')


def visualizza(request):
    foto_lista = FotoBlob.objects.all()
    return render(request, 'visualizza.html', {'foto_lista': foto_lista})


def aggiorna(request, id):
    foto_obj = get_object_or_404(FotoBlob, id=id)
    if request.method == 'POST' and request.FILES.get('nuova_foto'):
        file_caricato = request.FILES['nuova_foto']
        foto_obj.dati_immagine = file_caricato.read()
        foto_obj.save()
    return redirect('visualizza')


def cancella(request, id):
    foto_obj = get_object_or_404(FotoBlob, id=id)
    if request.method == 'POST':
        foto_obj.delete()
    return redirect('visualizza')
