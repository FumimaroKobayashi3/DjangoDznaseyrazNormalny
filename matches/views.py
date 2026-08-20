from django.http import HttpResponse, Http404
from django.template import loader
from django.utils import timezone
from .models import Match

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