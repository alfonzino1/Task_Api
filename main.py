from typing import Generator
import uvicorn
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session,sessionmaker
from sqlalchemy import create_engine
from models import Base
import schemas, models
from schemas import TransactionRead

DATABASE_URI = 'sqlite:///db15.db'
engine = create_engine(
    DATABASE_URI,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
Base.metadata.create_all(bind=engine)
app = FastAPI()
@app.post(
    "/transactions",
    response_model=TransactionRead
)
def create_transaction(
        item: schemas.TransactionCreate,
        db: Session = Depends(get_db)
):
    db_item = models.Transaction(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
@app.get("/transactions", response_model=list[schemas.TransactionRead])
def read_transactions(db: Session = Depends(get_db)):
    return db.query(models.Transaction).all()

if __name__ == "__main__": uvicorn.run("main:app", reload=True)
