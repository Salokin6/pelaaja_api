from contextlib import asynccontextmanager 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware #cors mahdollistaa rajapinnan käyttämisen, eli mistä osoitteista API:in saa ottaa yhteyttä.
from .database.database import create_db
from .routers import players, events

@asynccontextmanager                
async def lifespan(app: FastAPI): #Käynnistää API:n ja sammuuttaa sen.
    print("Käynnistetään") 
    create_db() 
    yield                  #Lisäksi selkeyden vuoksi printataan tekstit, jotta tiedetään mitä tapahtuu.
    print("Sammutetaan")

app = FastAPI(lifespan=lifespan) 

app.add_middleware( #Perinteinen CORS pätkä, jonka avulla rajapinta saa yhteyden mistä tahansa.
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(players.router) #Liittää players.py tiedoston reitit mukaan.
app.include_router(events.router) #Liittää events.py tiedoston reitit mukaan.
