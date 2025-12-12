from django.db import models


class Kino(models.Model):
    nomi = models.CharField(max_length=255)
    direktor = models.CharField(max_length=255)
    chiqarilgan_yil = models.IntegerField()
    janr = models.CharField(max_length=100)
    reyting = models.FloatField()
    tavfsif = models.TextField()
    video = models.FileField(upload_to='videos/', null=True, blank=True)

    def __str__(self):
        return self.nomi
