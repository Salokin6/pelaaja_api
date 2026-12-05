from fastapi import APIRouter, Depends, status
from sqlmodel import Session
from ..database.database import get_session
from ..database import events_crud
from ..database.models import EventIn, EventOut

router = APIRouter(tags=["events"]) # Tiedoston reitit ja selaimen näkymä.


@router.get("/events", response_model=list[EventOut])
def get_all_events(*, session: Session = Depends(get_session), type: str | None = None): #Avaa ja sulkee tietokannan. type on käyttäjän kirjoittama arvo.
    return events_crud.get_all_events(session, type)


@router.get("/players/{player_id}/events", response_model=list[EventOut]) #Hakee datan suoraan, esim. /players/1/events.
def get_events_by_id(*, session: Session = Depends(get_session), player_id: int, type: str | None = None): 
    return events_crud.get_events_by_id(session, player_id, type)


@router.post("/players/{player_id}/events", status_code=status.HTTP_201_CREATED, response_model=EventOut) #Uuden datan luonti ja onnistuneesta luonnista palautetaan koodi 201, joka tarkoittaa, että luonti onnistui.
def create_new_event(*, session: Session = Depends(get_session), player_id: int, event_in: EventIn):
    return events_crud.create_new_event(session, player_id, event_in)