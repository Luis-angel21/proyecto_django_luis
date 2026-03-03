from django.db import models

class Video(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    url_video = models.URLField()

    def __str__(self):
        return self.titulo
