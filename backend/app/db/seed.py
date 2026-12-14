"""Idempotent seed with confirmed facts only. Run: python -m app.db.seed"""
from sqlalchemy import select

from app.db.session import Base, SessionLocal, engine
from app.models.portfolio import Experience, Project, Skill

PROJECTS = [
    ("echodash", "EchoDash — KI-Dashboard für Ultraschalldaten",
     "Backend-API für Ultraschallstudien, Aufnahmen und Datei-Uploads im SWT-Projekt "
     "an der TH Lübeck mit EchoScout GmbH: REST-CRUD-Endpunkte, PostgreSQL/SQLAlchemy-"
     "Modellierung und Migrationen, MinIO-Objektspeicher mit Presigned URLs und "
     "ZIP-Export, pytest-Unit-Tests, GitLab-Issues/Milestones/Reviews/CI-CD.",
     "Backend/DB-Team", "FastAPI, Python, PostgreSQL, MinIO, Docker Compose, Alembic, Vue.js, Vite, Pinia", None, True, 1),
    ("wikipedia-paraphraser", "Wikipedia Paraphraser",
     "Web-Technology-Projekt an der TH Lübeck: Wikipedia-Zusammenfassungen über die REST API (DE/EN) abrufen und mit einem LLM-Endpunkt paraphrasieren.",
     None, "Python, Streamlit, FastAPI, Uvicorn, Pandas, NumPy, LLM-Integration",
     "https://github.com/SushantKumarPandey/wikipedia-paraphraser", True, 2),
    ("fin-learn", "Fin Learn",
     "Desktop-Anwendung zum Lernen von Kryptowährungs-Konzepten.",
     None, "Python, PyQt6, Qt Designer", None, True, 3),
]
EXPERIENCE = [
    ("echoscout-echodash", "Software Development Project – Ultrasound Imaging Software (EchoDash)",
     "EchoScout GmbH · Praktikum", "Lübeck, Schleswig-Holstein, Deutschland · Hybrid",
     "Feb 2026 – Aug 2026", "", 1),
    ("lime-hamburg", "Studentenjob", "Lime, Hamburg · Job&Talent · Teilzeit, über Franz & Wach Personaldienstleistungen", "Hamburg, Deutschland",
     "Jun 2025 – Jul 2026", "", 2),
    ("hf-meyer-it-produktmanagement", "Werkstudent IT-Produktmanagement", "H. F. Meyer Maschinenbau GmbH",
     "Neustadt, Schleswig-Holstein, Deutschland", "Sep 2024 – Mai 2025", "", 3),
    ("th-luebeck-usability", "Werkstudent Usability Engineering",
     "Technische Hochschule Lübeck", "Lübeck, Schleswig-Holstein, Deutschland",
     "Sep 2023 – Feb 2024", "", 4),
    ("studentische-hilfskraft", "Studentische Hilfskraft", "Teilzeit", "Deutschland",
     "Jan 2021 – Mär 2023", "", 5),
]
SKILLS = [
    ("Languages", "Python"), ("Languages", "Java"), ("Languages", "C"),
    ("Languages", "JavaScript"), ("Languages", "TypeScript"), ("Languages", "SQL"),
    ("Backend", "FastAPI"), ("Backend", "Django"), ("Backend", "Streamlit"),
    ("Backend", "Pydantic"), ("Frontend", "Vue.js"), ("Frontend", "React"),
    ("Frontend", "Vite"), ("Frontend", "Tailwind CSS"), ("Frontend", "HTML/CSS"),
    ("Databases & Storage", "PostgreSQL"), ("Databases & Storage", "MySQL"),
    ("Databases & Storage", "SQLAlchemy"), ("Databases & Storage", "MinIO"),
    ("DevOps & Tools", "Docker"), ("DevOps & Tools", "GitLab CI/CD"),
    ("DevOps & Tools", "Kubernetes"), ("DevOps & Tools", "Git"),
    ("DevOps & Tools", "Linux"), ("Testing", "pytest"),
]


def seed() -> None:
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        for slug, title, desc, role, stack, repo, featured, order in PROJECTS:
            if not db.scalar(select(Project).where(Project.slug == slug)):
                db.add(Project(slug=slug, title=title, description=desc, role=role,
                               tech_stack=stack, repo_url=repo, featured=featured, sort_order=order))
        for slug, title, org, loc, period, desc, order in EXPERIENCE:
            if not db.scalar(select(Experience).where(Experience.slug == slug)):
                db.add(Experience(slug=slug, title=title, organisation=org, location=loc,
                                  period_label=period, description=desc, sort_order=order))
        for i, (category, name) in enumerate(SKILLS):
            if not db.scalar(select(Skill).where(Skill.category == category, Skill.name == name)):
                db.add(Skill(category=category, name=name, sort_order=i))
        db.commit()
    print("Seed complete: Sushant Kumar Pandey, Informatik/Softwaretechnik @ TH Lübeck, "
          "sushantkumarpandey07@gmail.com, https://github.com/SushantKumarPandey, "
          "https://www.linkedin.com/in/sushant-kumar-pandey-62ba1a307")


if __name__ == "__main__":
    seed()
