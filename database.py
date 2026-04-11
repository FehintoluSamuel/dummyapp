from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

database_url='sqlite:///./test.db'
engine=create_engine(database_url, connect_args={"check_same_thread": False}) #to connect to the database
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine) #to talk to the database
Base=declarative_base() #to create tables


