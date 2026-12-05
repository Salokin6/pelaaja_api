from fastapi import APIRouter, Depends, status
from sqlmodel import Session
from ..database.database import get_session
from ..database import players_crud
from ..database.models import PlayerIn, PlayerOut, PlayerWithEvents

router = APIRouter(prefix="/players", tags=["players"]) #Pelaajien reitit ja selaimen näkymä.


@router.get("", response_model=list[PlayerOut])
def get_all_players(*, session: Session = Depends(get_session)):  #Hakee kaikki pelaajat 
    return players_crud.get_all_players(session)


@router.post("", status_code=status.HTTP_201_CREATED, response_model=PlayerOut)
def create_new_player(*, session: Session = Depends(get_session), player_in: PlayerIn): # Uuden pelaajan luonti.
    return players_crud.create_new_player(session, player_in) 


@router.get("/{player_id}", response_model=PlayerWithEvents)
def get_player_by_id(*, session: Session = Depends(get_session), player_id: int): #Yksittäisen pelaajan haku ID:n perusteella.
    return players_crud.get_player_by_id(session, player_id)