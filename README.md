# Salon Urody BAD ANGEL — strona

Statyczna strona (bez zależności). Otwórz przez lokalny serwer:

```
cd "Salon Urody BAD ANGEL"
python3 -m http.server 8777
# http://localhost:8777
```

Regeneracja stron po zmianie danych: `python3 build.py`

## Zdjęcia — wrzuć do folderu `assets/` (nazwy dokładnie takie):

Do czasu dodania plików w tych miejscach wyświetla się elegancki ciemny gradient.

**Tło / sekcje główne:**
- `assets/hero.jpg` — duże tło hero na stronie głównej (opcjonalnie, np. wnętrze salonu)
- `assets/feature-nails.jpg` — sekcja „Paznokcie”
- `assets/feature-lashes.jpg` — sekcja „Rzęsy i brwi”

**Usługi (kafelki + baner podstrony):**
- `assets/usluga-manicure.jpg` — Manicure
- `assets/usluga-pedicure.jpg` — Pedicure
- `assets/usluga-rzesy.jpg` — Przedłużanie rzęs
- `assets/usluga-brwi.jpg` — Brwi i rzęsy
- `assets/usluga-masaz.jpg` — Masaż
- `assets/usluga-spa.jpg` — SPA dłoni i stóp
- `assets/usluga-blizny.jpg` — Blizny i rozstępy
- `assets/usluga-makijaz.jpg` — Makijaż i włosy

**Mastrzy (kafelek + portret na podstronie):**
- `assets/mistrz-emilia.jpg` — Emilia (Stylizacja paznokci, brwi i rzęs)
- `assets/mistrz-natasha.jpg` — Natasha (Paznokcie, brwi i rzęsy)
- `assets/mistrz-ola.jpg` — Ola (Paznokcie, rzęsy i brwi)
- `assets/mistrz-wiktoria-paznokcie.jpg` — Wiktoria (Stylistka paznokci)
- `assets/mistrz-elena.jpg` — Elena (Rzęsy i brwi)
- `assets/mistrz-julia.jpg` — Julia (Brwi i rzęsy)
- `assets/mistrz-wiktoria.jpg` — Viktoriia (Mikroneedling i blizny)
- `assets/mistrz-diana.jpg` — Diana (Makijaż i stylizacja włosów)
- `assets/mistrz-oksana.jpg` — Oksana (Masaż i przedłużanie włosów)

## Rezerwacja
Każdy przycisk „Rezerwuj / Zarezerwuj” prowadzi na Instagram salonu (Booksy tymczasowo wyłączone).

## Uwaga
Biografie mastrów to teksty startowe — możesz je edytować w `build.py` (lista MASTERS) i uruchomić `python3 build.py`.
