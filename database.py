from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url= "postgresql://postgres:Vaibhav#03@localhost:5432/Practice"
engine= create_engine(db_url)
session= sessionmaker(autocommit= False, autoflush=False, bind=engine)