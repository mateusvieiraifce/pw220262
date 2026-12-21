from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

DATABASE_URL = "mysql+pymysql://root:Pam@0807@localhost:3306/sistema_biblioteca"

Base = declarative_base()
engine = create_engine(DATABASE_URL)