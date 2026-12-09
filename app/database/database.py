from sqlmodel import Session, create_engine, SQLModel 

connect_args = {'check_same_thread': False}
engine = create_engine("sqlite:///players.db", echo=True, #Määrittää players.db ja tulostaa SQL-lauseet.
                       connect_args=connect_args)

def create_db():    
    SQLModel.metadata.create_all(engine) #Luo tietokantatiedoston jos sitä ei ole olemassa.

def get_session():
    with Session(engine) as session: #Pyytää istunnon tietokantaan ja sulkee sen kun se on käytetty.
        yield session 