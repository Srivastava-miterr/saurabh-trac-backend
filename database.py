#from sqlalchemy import create_engine
#from sqlalchemy.orm import sessionmaker
#
#db_url = "postgresql+psycopg2://postgres:1234567890@localhost:5432/saurabh1"
#engine = create_engine(db_url)
#session = sessionmaker(autocommit = False,autoflush = False, bind = engine)
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url =  os.getenv("DATABASE_URL","postgresql+psycopg2://postgres:1234567890@localhost:5432/saurabh1")
if db_url.startswith("postgres://"):
    db_url=db_url.replace("postgres://","postgresql+psycopg2://",1)
engine = create_engine(db_url)
session=sessionmaker(autocommit =False,autoflush=False,bind=engine)    

                      