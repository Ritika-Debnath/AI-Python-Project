import os
import re
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

# Automatically find isrgrootx1.pem next to db.py (works locally & on Render)
CERT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "isrgrootx1.pem")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing. Add it to .env locally and Render Environment Variables.")

# If URL contains ssl_ca=..., replace it with the correct local absolute path
if "ssl_ca=" in DATABASE_URL:
    DATABASE_URL = re.sub(r"ssl_ca=[^&]+", f"ssl_ca={CERT_PATH}", DATABASE_URL)


# This is the database engine that will be used to connect to the database.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping= True,    # This option checks the connection before using it, which helps to avoid errors due to stale connections.
)

SessionLocal = sessionmaker(bind = engine)      # bind = True means that the sessionmaker will be bound to the engine we created earlier. This allows us to create sessions that are connected to our database.
Base = declarative_base()   # This line means that we are creating a `base` class for our database models. All the models we define will inherit from this base class, which provides them with the necessary functionality to interact with the database.
