from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
from database import engine, SessionLocal
import crud, schemas


models.Base.metadata.create_all(bind=engine)

app =FastAPI()

def get_db():
    db= SessionLocal()

    try:
        yield db
    finally:
        db.close()

@app.post("/users")
def create(user : schemas.UserCreate, db: Session=Depends(get_db)):
    return crud.create_user(db, user)

@app.get("/users")
def read(db:Session=Depends(get_db)):
    return crud.get_users(db)
@app.get("/users/{user_id}")
def read_one(user_id:int , db:Session=Depends(get_db)):
    return crud.get_user(db, user_id)
@app.put("/users/{user_id}")
def update(user_id :int , user:schemas.UserCreate, db:Session=Depends(get_db)):
    return crud.update_user(db,user_id, user)
@app.patch("/users/{user_id}")
def patch(user_id:int , user:schemas.UserUpdate , db:Session=Depends(get_db)):
    return crud.patch_user(db, user_id, user)
@app.delete("/users/{user_id}")
def delete(user_id: int , db: Session = Depends(get_db)):
    return crud.delete_user(db, user_id)        
