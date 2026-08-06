from django.contrib import admin
from .models import Match, Player
# Register your models here.
# вот короче регистр моделей я не совсем понимаю как это делается
admin.site.register(Player)
admin.site.register(Match)
