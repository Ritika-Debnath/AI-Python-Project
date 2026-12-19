from sqlalchemy import Column, Integer, String, Text, ForeignKey
from db import Base, engine

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String(100), unique=True)
    password = Column(String(20))

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    resume_text = Column(Text)
    result = Column(Text)



# Create the tables in the database
if __name__ == "__main__":
# This line creates all the tables defined in the models (User and Report) in the database. The `bind=engine` argument specifies that the tables should be created using the database engine we defined earlier.
    Base.metadata.create_all(bind=engine)   
    print("Tables created successfully!")
