# Demo Web Shop – automatizovano testiranje korisničkog naloga

Seminarski rad iz predmeta **Obezbeđenje kvaliteta softvera**.
Automatizovani testovi za registraciju, prijavu i odjavu korisnika u web aplikaciji
[Demo Web Shop](https://demowebshop.tricentis.com/).

## Tehnologije
- Python 3
- Selenium WebDriver
- pytest (+ pytest-html za izveštaj)

## Šta se testira (18 testova)
| Klasa | Opis |
|-------|------|
| `TestRegistracija` | uspešna registracija, prazno ime, prazan email, različite lozinke |
| `TestLogin` | uspešan login, pogrešna lozinka, nepostojeći korisnik, prazan email/lozinka |
| `TestLogout` | uspešna odjava |
| `TestUI` | naslovi stranica, Register/Login linkovi, search polje, logo |
| `TestPerformance` | vreme registracije |

## Preduslovi
- Instaliran Google Chrome (Selenium 4 sam preuzima odgovarajući driver)

## Pokretanje
```bash
pip install -r requirements.txt
pytest -v test_projekat.py
```

Sa HTML izveštajem:
```bash
pytest -v test_projekat.py --html=report.html --self-contained-html
```

## Napomene
- Testovi koriste javni sajt, pa rezultati (naročito `test_vreme_registracije`) zavise od mreže.
- Svaki test registracije koristi jedinstvenu email adresu generisanu iz trenutnog vremena.

## Dokumentacija
U folderu [`docs/`](docs/) nalaze se seminarski rad i prijava projekta.

## Autor
Saša Stojković 247/25
