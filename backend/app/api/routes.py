from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.portfolio import ContactRequest, Experience, Project, Skill
from app.schemas.portfolio import (ChatIn, ChatOut, ContactIn, ExperienceOut,
                                   ProjectOut, SkillOut)
from app.services import chat_service

router = APIRouter(prefix="/api", tags=["portfolio"])


@router.get("/projects", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    rows = db.scalars(select(Project).order_by(Project.sort_order)).all()
    return [{**r.__dict__, "tech_stack": [t.strip() for t in r.tech_stack.split(",") if t.strip()]}
            for r in rows]


@router.get("/experience", response_model=list[ExperienceOut])
def list_experience(db: Session = Depends(get_db)):
    return db.scalars(select(Experience).order_by(Experience.sort_order)).all()


@router.get("/skills", response_model=list[SkillOut])
def list_skills(db: Session = Depends(get_db)):
    return db.scalars(select(Skill).order_by(Skill.category, Skill.sort_order)).all()


@router.post("/chat", response_model=ChatOut)
def chat(payload: ChatIn, db: Session = Depends(get_db)):
    answer, sources = chat_service.answer(db, payload.message, payload.session_id)
    return ChatOut(answer=answer, sources=sources)


@router.post("/contact", status_code=status.HTTP_201_CREATED)
def contact(payload: ContactIn, db: Session = Depends(get_db)):
    db.add(ContactRequest(**payload.model_dump()))
    db.commit()
    return {"status": "received"}
