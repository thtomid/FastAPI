from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


# -------------- Sqlite ---------------
SQLALCHEMY_DATABASE_URI = 'sqlite:///todosapp.db'

engine = create_engine(SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread": False})

# ------------ PostgreSQL -------------
# SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:1372-2731@localhost/TodoApplicationDatabase'
#
# engine = create_engine(SQLALCHEMY_DATABASE_URI)

# -------------- MySQL ---------------
# SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:1372Omid2731@localhost:3306/TodoApplicationDatabase'
#
# engine = create_engine(SQLALCHEMY_DATABASE_URI)

# ------------------------------------
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()