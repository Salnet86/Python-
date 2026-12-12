from django.db import models


class Insegnante(models.Model):
    nome = models.CharField(max_length=100)
    cognome = models.CharField(max_length=100)
    data_nascita = models.DateField()
    foto = models.ImageField(
        upload_to='insegnanti/',
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.nome} {self.cognome}"
