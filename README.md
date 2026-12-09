# PelaajaAPI

FastAPI- ja SQLModel-pohjainen rajapinta pelaajien ja pelitapahtumien hallintaan. Tietokantana toimii paikallinen SQLite (`players.db`), joka luodaan automaattisesti sovelluksen käynnistyessä.

## Asennus ja käynnistys

1. Kloonaa repositorio ja siirry projektin juurikansioon:
```bash
git clone https://github.com/Salokin6/pelaaja_api.git
cd pelaaja_api
```

2. Luo ja aktivoi virtuaaliympäristö:
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

3. Asenna riippuvuudet:
```bash
pip install -r requirements.txt
```

4. Käynnistä palvelin projektin juurikansiosta:
```bash
uvicorn app.main:app --reload
```

API vastaa osoitteessa `http://127.0.0.1:8000` ja dokumentaatio löytyy osoitteesta `http://127.0.0.1:8000/docs`.

## Reitit

* `GET /players` – Hakee kaikki pelaajat
* `POST /players` – Luo uuden pelaajan (`{"name": "Pelaaja 1"}`)
* `GET /players/{player_id}` – Hakee pelaajan tiedot ja tapahtumat
* `GET /events` – Hakee kaikki tapahtumat (valinnainen suodatus `?type=level_started` tai `?type=level_solved`)
* `GET /players/{player_id}/events` – Hakee tietyn pelaajan tapahtumat (tukee myös `type`-suodatusta)
* `POST /players/{player_id}/events` – Luo pelaajalle tapahtuman (`{"type": "level_started", "detail": "Level 1"}`). Sallitut tyypit: `level_started`, `level_solved`