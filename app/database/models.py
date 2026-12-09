from sqlmodel import SQLModel, Field
from datetime import datetime, timezone #Datetime päivämäärän ja kellonajan käsittelyyn.

class PlayerBase(SQLModel): #Määrittää yhteisen pohjan pelaajille, eli pelaajan nimen "name".
    name: str


class PlayerIn(PlayerBase): #Määrittelee sisään tulevan datan eli nimen.
    pass


class PlayerOut(PlayerBase, table=True): #Määrittelee pelaajien tietokantataulun. 
    id: int | None = Field(default=None, primary_key=True)

class EventBase(SQLModel): #Luo yhteisen pohjan kaikille tapahtumille, eli tapahtuman tyypin ja kuvauksen.
    type: str              # esim. "level_started" ja tarkempi kuvaus, kuten "level 1" jne.
    detail: str


class EventIn(EventBase): #Perii EventBase luokasta "type" ja "detail" kentät. Tämä siksi, että käyttäjän ei itse tarvitse keksiä id:tä tai kellonaikaa.
    pass


class EventOut(EventBase, table=True):
    id: int | None = Field(default=None, primary_key=True)    #id määrittää uniikin avaimen jokaiselle tapahtumalle.
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc)) # timestsamp hakee päivämäärän automaattisesti. Lambda varmistaa, että se haetaan luontihetkellä.
    player_id: int = Field(foreign_key="playerout.id")      # player_id toimii avaimena, joka linkittää tapahtuman tiettyyn pelaajaan.


class PlayerWithEvents(PlayerBase): # Vastausmalli yhden pelaajan hakua varten eli nimi, id ja tapahtumat.
    id: int
    events: list[EventOut]