from django.urls import path
from . import views

app_name = 'nieruchomosci'

urlpatterns = [
    path('', views.home, name='home'),
    path('typy_nieruchomosci/', views.typy_nieruchomosci_lista, name='typy_nieruchomosci_lista'),
    path('typ_nieruchomosci/<int:typ_nieruchomosci_id>/', views.typ_nieruchomosci_szczegoly, name='typ_nieruchomosci_szczegoly'),
    path('typ_nieruchomosci/dodaj/', views.typ_nieruchomosci_dodaj, name='typ_nieruchomosci_dodaj'),
    path('typ_nieruchomosci/edytuj/<int:typ_nieruchomosci_id>/', views.typ_nieruchomosci_edytuj, name='typ_nieruchomosci_edytuj'),
    path('typ_nieruchomosci/usun/<int:typ_nieruchomosci_id>/', views.typ_nieruchomosci_usun, name='typ_nieruchomosci_usun'),
    path('nieruchomosci/', views.nieruchomosci_lista, name='nieruchomosci_lista'),
    path('nieruchomosc/<str:kategoria>/<int:nieruchomosc_id>/', views.nieruchomosc_szczegoly, name='nieruchomosc_szczegoly'),
    path('nieruchomosc/dodaj/', views.nieruchomosc_dodaj, name='nieruchomosc_dodaj'),
    path('nieruchomosc/edytuj/<str:kategoria>/<int:nieruchomosc_id>/', views.nieruchomosc_edytuj, name='nieruchomosc_edytuj'),
    path('nieruchomosc/usun/<str:kategoria>/<int:nieruchomosc_id>/', views.nieruchomosc_usun, name='nieruchomosc_usun'),
    path('przeznaczenia/', views.przeznaczenia_lista, name='przeznaczenia_lista'),
    path('przeznaczenie/<int:przeznaczenie_id>/', views.przeznaczenie_szczegoly, name='przeznaczenie_szczegoly'),
    path('przeznaczenie/dodaj/', views.przeznaczenie_dodaj, name='przeznaczenie_dodaj'),
    path('przeznaczenie/edytuj/<int:przeznaczenie_id>/', views.przeznaczenie_edytuj, name='przeznaczenie_edytuj'),
    path('przeznaczenie/usun/<int:przeznaczenie_id>/', views.przeznaczenie_usun, name='przeznaczenie_usun'),
]
