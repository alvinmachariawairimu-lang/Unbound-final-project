from django.db import models


# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    subject= models.TextField(max_length=100, null=True, blank=True)
    message = models.TextField(max_length=400)
    def __str__(self):
        return self.name
class Index(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
