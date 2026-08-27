from django.http import HttpResponse, Http404
from django.template import loader
from django.utils import timezone
from .models import Match, SportTournament
from .forms import CreateMatchesForm, CreateTournamentForm
from django.shortcuts import render, redirect

def matches(request):
    template = loader.get_template('matches/matches.html')
    all_matches = Match.objects.all().order_by('-start_time')
    rend = template.render({'matches': all_matches, 'title': 'Все матчи'}, request)
    return HttpResponse(rend)

def live(request):
    template = loader.get_template('matches/matches.html')
    now = timezone.now()
    live_matches = Match.objects.filter(start_time__lte=now, end_time__gte=now).order_by('-start_time')
    rend = template.render({'matches': live_matches, 'title': 'Матчи в эфире (LIVE)'}, request)
    return HttpResponse(rend)

def future(request):
    template = loader.get_template('matches/matches.html')
    now = timezone.now()
    future_matches = Match.objects.filter(start_time__gt=now).order_by('start_time')
    rend = template.render({'matches': future_matches, 'title': 'Предстоящие матчи'}, request)
    return HttpResponse(rend)
def match_det(request, match_id):
    now = timezone.now()
    template = loader.get_template('matches/match_det.html')
    try:
        match = Match.objects.get(pk=match_id)
    except Match.DoesNotExist:
        raise Http404("Матч не найден")
    rend = template.render({'match': match}, request)
    return HttpResponse(rend)


def tournaments(request):
    template = loader.get_template('matches/tournaments.html')
    all_tournaments = SportTournament.objects.all()
    now = timezone.now()

    for t in all_tournaments:
        t.finished_count = t.matches.filter(end_time__lt=now).count()

    rend = template.render({'tournaments': all_tournaments, 'title': 'Список турниров'}, request)
    return HttpResponse(rend)


def tournament_det(request, tournament_id):
    template = loader.get_template('matches/tournament_det.html')
    try:
        tournament = SportTournament.objects.get(pk=tournament_id)
    except SportTournament.DoesNotExist:
        raise Http404("Турнир не найден")

    matches_list = tournament.matches.all().order_by('start_time')

    context = {
        'tournament': tournament,
        'matches': matches_list
    }
    rend = template.render(context, request)
    return HttpResponse(rend)

def matches_create(request):
    if request.method == "GET":
        form = CreateMatchesForm()
        template = loader.get_template('matches/matches_create.html')
        rend = template.render({"form": form}, request)
        return HttpResponse(rend)
    elif request.method == "POST":
        form_data = CreateMatchesForm(request.POST)
        if form_data.is_valid():
            form_data.save
            return redirect("CREATEMATCHESFORM")
        template = loader.get_template('matches/matches_create.html')
        rend = template.render({"form": form}, request)
        return HttpResponse(rend)


def tournament_create(request):
    if request.method == "GET":
        form = CreateTournamentForm()
        template = loader.get_template('matches/tournament_create.html')
        rend = template.render({"form": form}, request)
        return HttpResponse(rend)
    elif request.method == "POST":
        form_data = CreateTournamentForm(request.POST)
        if form_data.is_valid():
            form_data.save
            return redirect("CREATETOURNAMENTFORM")
        template = loader.get_template('matches/tournament_create.html')
        rend = template.render({"form": form}, request)
        return HttpResponse(rend)
