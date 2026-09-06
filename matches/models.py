from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Player(models.Model):
    name = models.CharField(max_length=150)
    surname = models.CharField(max_length=150)
    num = models.IntegerField()

    def __str__(self):
        return f"{self.name} {self.surname}"


class SportTournament(models.Model):
    name = models.CharField(max_length=150, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to='tournaments/', null=True, blank=True)

    def __str__(self):
        return self.name if self.name else "Турнир"


class Match(models.Model):
    location = models.CharField(max_length=150)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    home = models.CharField(max_length=150)
    visitors = models.CharField(max_length=150)
    home_score = models.IntegerField(default=0)
    visitors_score = models.IntegerField(default=0)
    winner = models.CharField(null=True, blank=True, max_length=150)
    tournament = models.ForeignKey("SportTournament", related_name="matches", on_delete=models.SET_NULL, null=True, blank=True)
    image = models.ImageField(upload_to='matches/', null=True, blank=True)

    def __str__(self):
        return f"{self.home} vs {self.visitors}"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def __str__(self):
        return f"Профиль {self.user.username}"