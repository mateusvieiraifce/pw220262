from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.engine import URL

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Pam@0807",
    host="localhost",
    database="pamela_sistema_biblioteca"
)

engine = create_engine(DATABASE_URL)
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine, expire_on_commit=False)

Base = declarative_base()


