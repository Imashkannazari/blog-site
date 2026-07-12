from django.db import models

# Create your models here.
class Post(models.Model):
    titile = models.CharField(max_length=255)
    content = models.TextField()