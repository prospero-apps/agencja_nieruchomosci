from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from .models import TypNieruchomosci, PrzeznaczenieMPZP, Nieruchomosc, Niezabudowana, Zabudowana, Lokal
from .forms import TypNieruchomosciForm, PrzeznaczenieMPZPForm, NiezabudowanaForm, ZabudowanaForm, LokalForm

# Create your views here.

def home(request):
    return render(request, 'nieruchomosci/home.html')

def typy_nieruchomosci_lista(request):    
    typy_nieruchomosci = TypNieruchomosci.objects.all()
    return render(request, 'nieruchomosci/typy_nieruchomosci_lista.html', {'typy_nieruchomosci': typy_nieruchomosci})

def typ_nieruchomosci_szczegoly(request, typ_nieruchomosci_id):
    try:
        typ_nieruchomosci = TypNieruchomosci.objects.get(pk=typ_nieruchomosci_id)
    except TypNieruchomosci.DoesNotExist:
        raise Http404("Typ nieruchomości nie istnieje")
    return render(request, 'nieruchomosci/typ_nieruchomosci_szczegoly.html', {'typ_nieruchomosci': typ_nieruchomosci})

def typ_nieruchomosci_dodaj(request):
    if request.method == "POST":
        form = TypNieruchomosciForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('nieruchomosci:typy_nieruchomosci_lista')
    else:
        form = TypNieruchomosciForm()
    return render(request, 'nieruchomosci/typ_nieruchomosci_dodaj.html', {'form': form})


def typ_nieruchomosci_edytuj(request, typ_nieruchomosci_id):
    typ_nieruchomosci = get_object_or_404(TypNieruchomosci, pk=typ_nieruchomosci_id)
    if request.method == "POST":
        form = TypNieruchomosciForm(request.POST, instance=typ_nieruchomosci)
        if form.is_valid():
            form.save()
            return redirect('nieruchomosci:typy_nieruchomosci_lista')
    else:
        form = TypNieruchomosciForm(instance=typ_nieruchomosci)
    return render(request, 'nieruchomosci/typ_nieruchomosci_edytuj.html', {'form': form})


def typ_nieruchomosci_usun(request, typ_nieruchomosci_id):
    typ_nieruchomosci = get_object_or_404(TypNieruchomosci, pk=typ_nieruchomosci_id)
    typ_nieruchomosci.delete()
    return redirect('nieruchomosci:typy_nieruchomosci_lista')


def przeznaczenia_lista(request):
    przeznaczenia = PrzeznaczenieMPZP.objects.all()
    return render(request, 'nieruchomosci/przeznaczenia_lista.html', {'przeznaczenia': przeznaczenia})

def przeznaczenie_szczegoly(request, przeznaczenie_id):
    przeznaczenie = get_object_or_404(PrzeznaczenieMPZP, pk=przeznaczenie_id)
    return render(request, 'nieruchomosci/przeznaczenie_szczegoly.html', {'przeznaczenie': przeznaczenie})

def przeznaczenie_dodaj(request):
    if request.method == "POST":
        form = PrzeznaczenieMPZPForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('nieruchomosci:przeznaczenia_lista')
    else:
        form = PrzeznaczenieMPZPForm()
    return render(request, 'nieruchomosci/przeznaczenie_dodaj.html', {'form': form})

def przeznaczenie_edytuj(request, przeznaczenie_id):
    przeznaczenie = get_object_or_404(PrzeznaczenieMPZP, pk=przeznaczenie_id)
    if request.method == "POST":
        form = PrzeznaczenieMPZPForm(request.POST, instance=przeznaczenie)
        if form.is_valid():
            form.save()
            return redirect('nieruchomosci:przeznaczenia_lista')
    else:
        form = PrzeznaczenieMPZPForm(instance=przeznaczenie)
    return render(request, 'nieruchomosci/przeznaczenie_edytuj.html', {'form': form})

def przeznaczenie_usun(request, przeznaczenie_id):
    przeznaczenie = get_object_or_404(PrzeznaczenieMPZP, pk=przeznaczenie_id)
    przeznaczenie.delete()
    return redirect('nieruchomosci:przeznaczenia_lista')

def nieruchomosci_lista(request):
    niezabudowane = Niezabudowana.objects.all()
    zabudowane = Zabudowana.objects.all()
    lokale = Lokal.objects.all()
    context = {
        'niezabudowane': niezabudowane,
        'zabudowane': zabudowane,
        'lokale': lokale,
    }
    return render(request, 'nieruchomosci/nieruchomosci_lista.html', context)

def nieruchomosc_szczegoly(request, kategoria, nieruchomosc_id):
    if kategoria == 'niezabudowana':
        nieruchomosc = get_object_or_404(Niezabudowana, pk=nieruchomosc_id)
    elif kategoria == 'zabudowana':
        nieruchomosc = get_object_or_404(Zabudowana, pk=nieruchomosc_id)
    elif kategoria == 'lokal':
        nieruchomosc = get_object_or_404(Lokal, pk=nieruchomosc_id)
    else:
        nieruchomosc = None
    return render(request, 'nieruchomosci/nieruchomosc_szczegoly.html', {'nieruchomosc': nieruchomosc, 'kategoria': kategoria})

def nieruchomosc_dodaj(request):
    kategoria = request.GET.get('kategoria', 'niezabudowana')  
    if request.method == 'POST':
        kategoria = request.POST.get('kategoria')
        if kategoria == 'niezabudowana':
            form = NiezabudowanaForm(request.POST)
        elif kategoria == 'zabudowana':
            form = ZabudowanaForm(request.POST)
        elif kategoria == 'lokal':
            form = LokalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('nieruchomosci:nieruchomosci_lista')
    else:
        if kategoria == 'niezabudowana':
            form = NiezabudowanaForm()
        elif kategoria == 'zabudowana':
            form = ZabudowanaForm()
        elif kategoria == 'lokal':
            form = LokalForm()
    return render(request, 'nieruchomosci/nieruchomosc_dodaj.html', {'form': form, 'kategoria': kategoria})


def nieruchomosc_edytuj(request, kategoria, nieruchomosc_id):
    if kategoria == 'niezabudowana':
        nieruchomosc = get_object_or_404(Niezabudowana, pk=nieruchomosc_id)
        form_class = NiezabudowanaForm
    elif kategoria == 'zabudowana':
        nieruchomosc = get_object_or_404(Zabudowana, pk=nieruchomosc_id)
        form_class = ZabudowanaForm
    elif kategoria == 'lokal':
        nieruchomosc = get_object_or_404(Lokal, pk=nieruchomosc_id)
        form_class = LokalForm

    if request.method == 'POST':
        form = form_class(request.POST, instance=nieruchomosc)
        if form.is_valid():
            form.save()
            return redirect('nieruchomosci:nieruchomosci_lista')
    else:
        form = form_class(instance=nieruchomosc)

    return render(request, 'nieruchomosci/nieruchomosc_edytuj.html', {'form': form, 'kategoria': kategoria})

def nieruchomosc_usun(request, kategoria, nieruchomosc_id):
    if kategoria == 'niezabudowana':
        nieruchomosc = get_object_or_404(Niezabudowana, pk=nieruchomosc_id)
    elif kategoria == 'zabudowana':
        nieruchomosc = get_object_or_404(Zabudowana, pk=nieruchomosc_id)
    elif kategoria == 'lokal':
        nieruchomosc = get_object_or_404(Lokal, pk=nieruchomosc_id)
        
    nieruchomosc.delete()
    return redirect('nieruchomosci:nieruchomosci_lista')
