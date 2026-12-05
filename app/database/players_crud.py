from fastapi import HTTPException, status
from sqlmodel import Session, select
from .models import PlayerIn, PlayerOut, EventOut


def get_all_players(session: Session):
    return session.exec(select(PlayerOut)).all() #Kerää pelajaat ja palauttaa ne listana.


def create_new_player(session: Session, player_in: PlayerIn): #Lisää ja tallentaa pelaajan.
    player = PlayerOut.model_validate(player_in)
    session.add(player)
    session.commit()
    session.refresh(player)
    return player


def get_player_by_id(session: Session, player_id: int): #Hakee pelaajan idn perusteella ja palauttaa pelaajan tiedot. Tekee error ilmoituksen jos pelaajaa ei löydy.
    player = session.get(PlayerOut, player_id)
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Player with id {player_id} not found."
        )
    events = session.exec(select(EventOut).where(EventOut.player_id == player_id)).all() # Hakee kaikki tämän pelaajan tapahtumat listaksi.
    return {"id": player.id, "name": player.name, "events": events} # Palauttaa pelaajan tiedot ja tapahtumat yhdessä.