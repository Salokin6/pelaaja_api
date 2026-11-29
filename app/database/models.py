from sqlmodel import SQLModel, Field


class PlayerBase(SQLModel): #Määrittää yhteisen pohjan pelaajille.
    name: str


class PlayerIn(PlayerBase): #Luo pelaajan tietokantaan eli siis pelaajan nimen.
    pass


class PlayerOut(PlayerBase, table=True): #Luo itse tietokantataulun pelaajille. 
    id: int | None = Field(default=None, primary_key=True)