import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# This is the database engine that will be used to connect to the database.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping= True,    # This option checks the connection before using it, which helps to avoid errors due to stale connections.
)

SessionLocal = sessionmaker(bind = engine)      # bind = True means that the sessionmaker will be bound to the engine we created earlier. This allows us to create sessions that are connected to our database.
Base = declarative_base()   # This line means that we are creating a `base` class for our database models. All the models we define will inherit from this base class, which provides them with the necessary functionality to interact with the database.