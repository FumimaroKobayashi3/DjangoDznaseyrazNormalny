from django.db import models

# Create your models here.
class Player(models.Model):
    name = models.CharField(max_length=150)
    surname = models.CharField(max_length=150)
    num = models.IntegerField()
    #деф стр советовали для удобства. поймите я только сегодня вник
    def __str__(self):
        return f"{self.name} {self.surname}"
class Match(models.Model):
    location = models.CharField(max_length=150)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    # хоум и визиторс взял из амер.футбола 
    #где хоум принято "наши" а визиторс "не наши" и это подсчёт очков у комманды
    #цифры дефолт 0 это дефолт 0 здесь я не обязан уточнять
    home = models.CharField(max_length=150)
    visitors = models.CharField(max_length=150)
    home_score = models.IntegerField(default=0)
    visitors_score = models.IntegerField(default=0)
    winner = models.CharField(null=True, blank=True, max_length=150)
    #короче нулл тру и бланк тру нужны здесь как костыли чтобы не жаловался джанго на сетНулл при миграции
    tournament = models.ForeignKey("SportTournament", related_name="tournament", on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return f"{self.home} vs {self.visitors}"
class SportTournament(models.Model):
    name = models.CharField(max_length=150, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.name