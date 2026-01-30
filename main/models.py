from django.db import models
from django.contrib.auth.models import AbstractUser

class Admin(AbstractUser):
    yosh = models.PositiveIntegerField()
    ish_vaqti = models.PositiveIntegerField()

class Suv(models.Model):
    brend = models.CharField(max_length=100)
    narx = models.PositiveIntegerField()
    litr = models.PositiveIntegerField()
    batafsil = models.TextField()

    def __str__(self):
        return self.brend

class Mijoz(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    manzil = models.TextField()
    qarz = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.ism

class Haydovchi(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    smena = models.CharField(max_length=50)

    def __str__(self):
        return self.ism

class Buyurtma(models.Model):
    suv = models.ForeignKey(Suv, on_delete=models.CASCADE)
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    sana = models.DateTimeField(auto_now_add=True)
    miqdor = models.PositiveIntegerField()
    umumiy_narx = models.PositiveIntegerField()
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True)
    haydovchi = models.ForeignKey(Haydovchi, on_delete=models.SET_NULL, null=True)

