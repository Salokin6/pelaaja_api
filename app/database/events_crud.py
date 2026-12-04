from fastapi import HTTPException, status
from sqlmodel import Session, select
from .models import EventIn, EventOut, PlayerOut


def get_all_events(session: Session, type: str = ""):   #Mikäli käyttäjä ei anna arvoa, sen oletusarvoksi tulee tyhjä merkkijono.
    if type != "":   # Suodattaa tietokannasta vain tyyppiin vastaavat tapahtumat, palautus tulee listana.
        return session.exec(select(EventOut).where(EventOut.type == type)).all()
    return session.exec(select(EventOut)).all()   # Jos tyyppiä ei anneta, haetaan ja palautetaan kaikki tapahtumat listana.


def get_events_by_id(session: Session, player_id: int, type: str = ""): #Pelaajien tarkistus eli hakee pelaajan.
    player = session.get(PlayerOut, player_id)          # Jos pelaajaa ei ole, niin suoritus katkaistaan ja palautetaan 404-virhe. 
    if not player:                                                
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Player with id {player_id} not found."
        )
    
    if type != "":          #Jos type on annettu ".where" rajaa tulokset sekä pelaajan että tapahtuman tyypin mukaan.
        return session.exec( 
            select(EventOut).where(EventOut.player_id == player_id, EventOut.type == type)
        ).all()
    return session.exec(select(EventOut).where(EventOut.player_id == player_id)).all() #Jos type jää tyhjäksi, niin palautetaan kaikki kyseisen pelaajan tapahtumat.


def create_new_event(session: Session, player_id: int, event_in: EventIn): #Varmistaa, että pelaaja löytyy tietokannasta, jotta tapahtumia ei voi luoda ilman pelaajaa.
    player = session.get(PlayerOut, player_id)    # PlayerOut haetaan ID:llä ja jos pelaaja löytyy, se tallentuu player muuttujaan.
    if not player:      
        raise HTTPException(   # raisella katkaistaan suoritus, jos tulee tyhjä tulos. Lisäksi palautetaan 404-virhe, joka kertoo, ettei pelaajaa löydy.
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Player with id {player_id} not found." 
        )
    event = EventOut.model_validate(event_in, update={"player_id": player_id}) # Yhdistää käyttäjän lähettämät tiedot eli "event_in" (type ja detail).
    session.add(event) # addaa tapahtuman odottamaan tallennusta.
    session.commit()    # Liittää tapahtuman tietokantaan.
    session.refresh(event) #Hakee tallennetun tiedon takaisin event muuttujaan.
    return event