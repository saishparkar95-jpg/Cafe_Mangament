from django.db import models

class MenuItem(models.Model):

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    price = models.IntegerField()

    quantity = models.IntegerField()

    def __str__(self):
        return self.name