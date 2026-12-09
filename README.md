# PelaajaAPI

FastAPI- ja SQLModel-pohjainen rajapinta pelaajien ja pelitapahtumien hallintaan. Tietokantana toimii paikallinen SQLite (`players.db`), joka luodaan automaattisesti sovelluksen käynnistyessä.

## Asennus ja käynnistys

1. Kloonaa repositorio ja siirry projektin juurikansioon:
```
git clone https://github.com/Salokin6/pelaaja_api.git
cd pelaaja_api
```

2. Luo ja aktivoi virtuaaliympäristö:
```
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

3. Asenna riippuvuudet:
```
pip install -r requirements.txt
```

4. Käynnistä palvelin projektin juurikansiosta:
```
fastapi dev app/main.py
```

API vastaa osoitteessa `http://127.0.0.1:8000` ja dokumentaatio löytyy osoitteesta `http://127.0.0.1:8000/docs`.

## Reitit

* `GET /players` – Hakee kaikki pelaajat
* `POST /players` – Luo uuden pelaajan (`{"name": "Pelaaja 1"}`)
* `GET /players/{player_id}` – Hakee pelaajan tiedot ja tapahtumat
* `GET /events` – Hakee kaikki tapahtumat (valinnainen suodatus `?type=level_started` tai `?type=level_solved`)
* `GET /players/{player_id}/events` – Hakee tietyn pelaajan tapahtumat (tukee myös `type`-suodatusta)
* `POST /players/{player_id}/events` – Luo pelaajalle tapahtuman (`{"type": "level_started", "detail": "Level 1"}`). Sallitut tyypit: `level_started`, `level_solved`

## PelaajaAPI projektin yhteenveto

Kurssilla tehtiin videon opastuksella kenkäAPI, jonka perusteella tehtiin oma harjoitus kirjoista. Tein molemmat API:t erikseen omina projekteinaan ja niiden perusteella sain hyvän
pohjan rakentaa PelaajaAPI. Tämä projekti tuntui paremmalta tässä kohtaa verrattuna AnturiAPI:in, koska päivät ovat täynnä myös muista projekteista sekä työharjoittelusta.

PelaajaAPI projektin käynnistys alkoi kokonaisuuden pohjarakenteesta eli ensimmäisenä
rakensin infrastruktuurin samalla tavalla kuin kenkä ja kirja -API:ssa. Sen jälkeen rakensin
API:a täysin samalla logiikalla, mitä kirja ja kenkäAPI:ssa oli aikaisemmin tehty. Koitin
tehdä välicommitteja loogisissa kohdissa ja samalla harjoittelin niiden tekemistä, koska en
ole tällaisia projekteja aikaisemmin GitHubiin asti vienyt. Sain samalla hyvää harjoittelua
versionhallintaan liittyen, joka oli omalla tavallaan myös mielenkiintoista.

Voisi siis ajatella, että tämä projekti seurasi täysin kenkäAPI:n jalanjälkiä ja koodi on myös
toteutettu samalla tavalla. Muutamia uusiakin asioita kuitenkin tuli, kuten CORS:in käyttö
sekä PelaajaAPI:lle uniikkeja asioita, kuten ”type” suodatus sekä timestamp.

Kaiken kaikkiaan olen tyytyväinen lopputulokseen ja projekti onnistui, kuten olin suunnitellut. Kävin koodin ja README-osion montaa kertaa läpi ja kaiken pitäisi olla ohjeiden mukaan tehty sekä toimia oikein.

## Tekoälyn käyttö projektin aikana

Kuten sanottu, projekti on kirjoitettu kenkä ja kirjaAPI:n jalanjälkiä seuraten. Vein sen käytännössä niin pitkälle samalla tyylillä, mitä oli mahdollista. Tämä antoi minulle suoraviivaisen suunnan mitä pitää tehdä ja tämä helpotti myös jatkokehityksen tekemistä, mitä PelaajaAPI:n ohjeissa tuli ilmi. Mutta tässä projektissa on hyödynnetty myös tekoälyä (Google
Geminiä). Käytin tekoälyä koodin tarkistamiseen ja edistin koodia keinoälyllä sen mukaan,
mitä tarvitsi. Tämä tarkoittaa käytännössä sitä, että mikäli koodi ei toiminut oikein, sain Geminin avulla selville mitä korjauksia koodi vaatii.

Projektin tiedostorakenne, tietokanta, virheenkäsittely, nimeämistyyli, syöte ja palautusmallit sekä reitit ovat tehty samalla logiikalla, mitä kurssin aikana käytiin läpi. PelaajaAPI:lle olennaiset asiat, kuten tapahtumien suodatus, timestamp ja CORS toivat käytännön isoimmat muutokset projektille. Jokainen pätkä koodia on kuitenkin tehty omalla logiikalla ja lopuksi tarkistettu tekoälyn avulla, jotta varmistuin sen oikeasta toimivuudesta.
Mainittakoon myös se, että minulla on VS-codessa tekoälyavusteinen lisäosa, joka ehdottaa koodia sitä mukaan mitä kirjoittaa. Totesin kuitenkin monessa kohtaa, että siihen ei voi
luottaa ollenkaan ja sen käyttö jäi enemmänkin tabulaattorin käyttöön lisäämään jo kirjoitettu koodi loppuun. Lopputarkistus on kuitenkin siis tehty Geminin avulla ja lopullinen testaus tehty dokumentaationäkymässä, jotta API oikeasti toimii kuten pitää.

Lisäksi versionhallinnassa pyysin apua Geminiltä, jotta sain ajatuksen siitä, mitä committeja kannattaa tehdä sekä miten itse README-osio kannattaa toteuttaa. Koodin kirjoituksen aikana tein jatkuvasti itselleni kommentteja mitä tapahtuu, jotta koodia pystyy myös
jälkikäteen tarkastelemaan selkeämmin. Tämä projekti oli mielestäni juuri sopiva omaan
tilanteeseeni ja oli todella hienoa, että kurssille annettiin mahdollisuus tehdä myös tällainen pienempi projekti.


