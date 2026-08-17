from django.shortcuts import render
from django.utils import timezone
from .models import Match

def matches(request):
    matches = Match.objects.all().order_by('-start_time')
    return render(request, 'matches/matches.html', {'matches': matches, 'title': 'Все матчи'})

def live(request):
    now = timezone.now()
    matches = Match.objects.filter(start_time__lte=now, end_time__gte=now).order_by('-start_time')
    return render(request, 'matches/matches.html', {'matches': matches, 'title': 'Матчи в эфире (LIVE)'})

def future(request):
    now = timezone.now()
    matches = Match.objects.filter(start_time__gt=now).order_by('start_time')
    return render(request, 'matches/matches.html', {'matches': matches, 'title': 'Предстоящие матчи'})