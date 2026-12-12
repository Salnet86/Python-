

# Create your models here.
import base64
from django.db import models


class FotoBlob(models.Model):
    dati_immagine = models.BinaryField()

    def get_immagine_base64(self):
        if self.dati_immagine:
            return base64.b64encode(self.dati_immagine).decode('utf-8')
        return ""
