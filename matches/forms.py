from django import forms
from django.contrib.auth.models import User
from .models import Match, SportTournament, UserProfile

class CreateMatchesForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ("tournament", "location", "start_time", "end_time", "home", "visitors", "home_score", "visitors_score", "winner", "image")


class CreateTournamentForm(forms.ModelForm):
    class Meta:
        model = SportTournament
        fields = ("name", "start_date", "end_date", "image")


class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Пароль")
    avatar = forms.ImageField(required=False, label="Аватар")

    class Meta:
        model = User
        fields = ("username", "password")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            avatar = self.cleaned_data.get("avatar")
            UserProfile.objects.create(user=user, avatar=avatar)
        return user