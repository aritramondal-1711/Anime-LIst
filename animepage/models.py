from django.db import models

# Create your models here.
class anime_model(models.Model):
    poster=models.TextField()
    name=models.CharField(max_length=250)
    description=models.TextField()
    url=models.TextField()

    def __str__(self):
        return self.name
