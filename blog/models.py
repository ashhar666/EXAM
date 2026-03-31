from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser

class login(AbstractUser):
    is_user = models.BooleanField(default=False)

class UserProfile(models.Model):
    user = models.OneToOneField(login, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    place = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Blog(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    image = models.FileField(upload_to="images/")
    date = models.DateField()
    author = models.ForeignKey(login, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.title