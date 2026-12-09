from fastapi import HTTPException, status
from sqlmodel import Session, select
from .models import EventIn, EventOut, PlayerOut

ALLOWED_TYPES = ["level_started", "level_solved"] # Sallitut eventtityypit.

def get_all_events(session: Session, type: str | None = None):   #Mikäli käyttäjä ei anna arvoa, oletusarvoksi tulee None.
    if type is not None:   # Suodattaa tietokannasta vain tyyppiin vastaavat tapahtumat, palautus tulee listana.
        if type not in ALLOWED_TYPES: # Jos syötetty arvo on joku muu, mitä on sallittu, niin suoritus katkaistaan ja palautetaan 400-virhe.
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown event type: {type}"
            )
        return session.exec(select(EventOut).where(EventOut.type == type)).all()
    return session.exec(select(EventOut)).all()   # Jos tyyppiä ei anneta, haetaan ja palautetaan kaikki tapahtumat listana.


def get_events_by_id(session: Session, player_id: int, type: str | None = None): #Pelaajien tarkistus ja hakee pelaajan tapahtumat.
    player = session.get(PlayerOut, player_id)          # Jos pelaajaa ei ole, niin suoritus katkaistaan ja palautetaan 404-virhe. 
    if not player:                                                
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Player with id {player_id} not found."
        )
    
    if type is not None:          
        if type not in ALLOWED_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown event type: {type}"
            )
        return session.exec(  #Jos type on annettu ".where" rajaa tulokset sekä pelaajan että tapahtuman tyypin mukaan.
            select(EventOut).where(EventOut.player_id == player_id, EventOut.type == type)
        ).all()
    return session.exec(select(EventOut).where(EventOut.player_id == player_id)).all() #Jos typeä ei anneta, niin palautetaan kaikki kyseisen pelaajan tapahtumat.


def create_new_event(session: Session, player_id: int, event_in: EventIn): #Varmistaa, että pelaaja löytyy tietokannasta, jotta tapahtumia ei voi luoda ilman pelaajaa.
    player = session.get(PlayerOut, player_id)    # PlayerOut haetaan ID:llä ja jos pelaaja löytyy, se tallentuu player muuttujaan.
    if not player:      
        raise HTTPException(   # raisella katkaistaan suoritus, jos tulee tyhjä tulos. Lisäksi palautetaan 404-virhe, joka kertoo, ettei pelaajaa löydy.
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Player with id {player_id} not found." 
        )
    if event_in.type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown event type: {event_in.type}"
        )
    
    event = EventOut.model_validate(event_in, update={"player_id": player_id}) # Yhdistää käyttäjän lähettämät tiedot eli "event_in" (type ja detail) sekä player_id:n olioksi.
    session.add(event) # addaa tapahtuman odottamaan tallennusta.
    session.commit()    # Liittää tapahtuman tietokantaan.
    session.refresh(event) #Hakee tallennetun tiedon takaisin event muuttujaan.
    return event