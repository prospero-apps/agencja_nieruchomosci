from django import forms
from .models import TypNieruchomosci, PrzeznaczenieMPZP, Nieruchomosc, Niezabudowana, Zabudowana, Lokal
from django.utils.safestring import mark_safe

class TypNieruchomosciWidget(forms.Select):
    def render(self, name, value, attrs=None, renderer=None):
        original_html = super().render(name, value, attrs, renderer)
        add_button = '<a href="/typ_nieruchomosci/dodaj/" class="btn btn-primary btn-sm ml-2">Dodaj typ nieruchomości</a>'
        return mark_safe(original_html + add_button)

class PrzeznaczenieMPZPWidget(forms.Select):
    def render(self, name, value, attrs=None, renderer=None):
        original_html = super().render(name, value, attrs, renderer)
        add_button = '<a href="/przeznaczenie/dodaj/" class="btn btn-primary btn-sm ml-2">Dodaj przeznaczenie w MPZP</a>'
        return mark_safe(original_html + add_button)

class TypNieruchomosciForm(forms.ModelForm):    
    class Meta:
        model = TypNieruchomosci
        fields = ['nazwa', 'kategoria']

class PrzeznaczenieMPZPForm(forms.ModelForm):
    class Meta:
        model = PrzeznaczenieMPZP
        fields = '__all__'

class NiezabudowanaForm(forms.ModelForm):
    typ_nieruchomosci = forms.ModelChoiceField(queryset=TypNieruchomosci.objects.all(), widget=TypNieruchomosciWidget)
    przeznaczenie_mpzp = forms.ModelChoiceField(queryset=PrzeznaczenieMPZP.objects.all(), widget=PrzeznaczenieMPZPWidget)
    class Meta:
        model = Niezabudowana
        fields = '__all__'

class ZabudowanaForm(forms.ModelForm):
    typ_nieruchomosci = forms.ModelChoiceField(queryset=TypNieruchomosci.objects.all(), widget=TypNieruchomosciWidget)
    przeznaczenie_mpzp = forms.ModelChoiceField(queryset=PrzeznaczenieMPZP.objects.all(), widget=PrzeznaczenieMPZPWidget)
    class Meta:
        model = Zabudowana
        fields = '__all__'

class LokalForm(forms.ModelForm):
    typ_nieruchomosci = forms.ModelChoiceField(queryset=TypNieruchomosci.objects.all(), widget=TypNieruchomosciWidget)
    class Meta:
        model = Lokal
        fields = '__all__'


