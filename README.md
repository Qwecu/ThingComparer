# Vertailupeli

Vertailupeli on interaktiivinen korttipeli, joka on rakennettu Pythonilla ja Tkinterillä.

## Asennus ja käynnistys

### Vaihtoehto 1: Windows - Helpoin tapa
1. Lataa ja asenna Python 3.x osoitteesta: https://www.python.org/downloads/
   - **Tärkeä:** Valitse "Add Python to PATH" asennuksen aikana
2. Lataa pelin tiedostot GitHubista
3. Kaksoisklikkaa `run.bat` tiedostoa peliä käynnistääkseen

### Vaihtoehto 2: Komentoriviltä
1. Varmista että Python 3 on asennettu
2. Avaa komentorivi ja siirry pelin hakemistoon
3. Suorita: `python main.py`

## Pelisäännöt

- Pelaajat vuoroensa aikana antavat numeron "Anna numero" -painikkeella
- Näytölle ilmestyy 3 satunnaista kategoriaa ja tekstikenttä vastauksen syöttöä varten
- Vapaaehtoinen nimi voidaan lisätä
- Noudata vastaus lähettää kortin listalle vasemmalle
- Kortteja voi järjestellä vetämällä hiirellä
- Kun haluat lopettaa, paina "Paljasta kaikki" piilottuneiden numeroiden näyttämiseksi

## Kategoriat

Kategoriat ladataan `categories.csv` tiedostosta. Voit muokata sitä tekstieditorissa lisätäksesi tai muuttaaksesi kategorioita.