from django.db import models

# Create your models here.
class TypNieruchomosci(models.Model):
    nazwa = models.CharField(max_length=64, default='Nieokreślony')
    kategorie = [('Niezabudowana', 'Niezabudowana'), 
            ('Zabudowana', 'Zabudowana'), 
            ('Lokal', 'Lokal')]
    kategoria = models.CharField(max_length=64, choices=kategorie, default='Niezabudowana')
    
    class Meta:
        verbose_name = 'Typ nieruchomości'
        verbose_name_plural = 'Typy nieruchomości'

    def __str__(self):
        return self.nazwa


class PrzeznaczenieMPZP(models.Model):
    nazwa = models.CharField(max_length=64, default='Nieokreślone')
    kategorie = [('Mieszkaniowe', 'Mieszkaniowe'), 
                 ('Usługowe', 'Usługowe'), 
                 ('Przemysłowe', 'Przemysłowe'),
                 ('Rolnicze', 'Rolnicze'),
                 ('Inne', 'Inne')]
    symbol = models.CharField(max_length=16)
    opis = models.CharField(max_length=128)
    kategoria = models.CharField(max_length=64, choices=kategorie, default='Mieszkaniowe')
    
    class Meta:
        verbose_name = 'Przeznaczenie w MPZP'
        verbose_name_plural = 'Przeznaczenia w MPZP'

    def __str__(self):
        return self.nazwa


class Nieruchomosc(models.Model):
    nazwa = models.CharField(max_length=64)
    typ_nieruchomosci = models.ForeignKey(TypNieruchomosci, on_delete=models.CASCADE)
    przeznaczenie_mpzp = models.ForeignKey(PrzeznaczenieMPZP, on_delete=models.CASCADE)
    numer_dzialki = models.CharField(max_length=15)
    powierzchnia = models.PositiveIntegerField()
    numer_kw = models.CharField(max_length=15)
    opis = models.TextField()

    class Meta:
        abstract = True
    
    def __str__(self):
        return self.nazwa


class Niezabudowana(Nieruchomosc):
    nawierzchnia = models.CharField(max_length=64)
    ogrodzenie = models.BooleanField(default=False)
    zagospodarowanie = models.TextField()
    
    class Meta:
        verbose_name = 'Nieruchomość niezabudowana'
        verbose_name_plural = 'Nieruchomości niezabudowane'


class Zabudowana(Nieruchomosc):
    powierzchnia_budynku = models.DecimalField(max_digits=8, decimal_places=2)
    liczba_kondygnacji = models.PositiveIntegerField()
    rodzaj_budynku = models.CharField(max_length=64)
    rok_budowy = models.PositiveIntegerField()
    
    class Meta:
        verbose_name = 'Nieruchomość zabudowana'
        verbose_name_plural = 'Nieruchomości zabudowane'


class Lokal(Nieruchomosc):
    pu = models.PositiveIntegerField()
    rodzaj_lokalu = models.CharField(max_length=64)
    pietro = models.IntegerField()
    liczba_pomieszczen = models.PositiveIntegerField()

    class Meta:
        verbose_name = 'Nieruchomość lokalowa'
        verbose_name_plural = 'Nieruchomości lokalowe'