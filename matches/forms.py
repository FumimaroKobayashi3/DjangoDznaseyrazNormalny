from django.forms import ModelForm
from .models import Match, SportTournament

class  CreateMatchesForm(ModelForm):
    class Meta:
        model = Match
        fields = ("location", "start_time", "end_time", "home", "visitors","home_score", "visitors_score", "winner")


class CreateTournamentForm(ModelForm):
    class Meta:
        model = SportTournament
        fields = ("name", "start_date", "end_date")