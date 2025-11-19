from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from . import models,schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

@app.get('/', response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post('/messages', response_model=schemas.MessageResponse)
def create_message(message: schemas.MessageCreate, db: Session = Depends(get_db)):
    db_message = models.Message(content =message.content)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

@app.post("/submit", response_class=HTMLResponse)
def submit_form(request: Request, content: str = Form(...), db: Session = Depends(get_db)):
    db_message = models.Message(content=content)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return templates.TemplateResponse("index.html", {"request": request, "message": "Mensagem enviada com sucesso!"})
