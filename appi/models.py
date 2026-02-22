from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Article(models.Model):
    titre = models.CharField(max_length=100)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre
    


class Profile(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    CNI = models.CharField(max_length=31)
    image = models.ImageField(upload_to="profiles")

class Automobile(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # -------------

class Pays(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=63)

class Ville(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=127)
    pays = models.ForeignKey(Pays, on_delete=models.CASCADE)

class Lieu(models.Model):
    id = models.BigAutoField(primary_key=True)
    ville = models.ForeignKey(Ville, on_delete=models.PROTECT)

class Transport(models.Model):
    id = models.BigAutoField(primary_key=True)
    nom = models.CharField(max_length=63)
    valeur = models.PositiveIntegerField()
    poid = models.FloatField()
    volume = models.PositiveIntegerField()
    fragile = models.BooleanField()
    impermeable = models.BooleanField()
    source = models.ForeignKey(Lieu, related_name="transport_source", on_delete=models.PROTECT)
    destination = models.ForeignKey(Lieu, related_name="transport_destination", on_delete=models.PROTECT)
    date = models.DateTimeField()
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

class ValidatedTransport(models.Model):
    id = models.BigAutoField(primary_key=True)
    transport = models.ForeignKey(Transport, editable=False, on_delete=models.SET_NULL)
    automobile = models.ForeignKey(Automobile, editable=False, on_delete=models.SET_NULL)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

