"""Local retrieval chat: answers only from seeded portfolio rows.

No external LLM/API key. Swap this service for a provider-backed
implementation later; keys belong in backend env vars only.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.portfolio import ChatMessage, Experience, Project, Skill

STOP = {"the", "a", "an", "is", "are", "what", "who", "tell", "me", "about",
        "der", "die", "das", "und", "ist", "was", "wer", "mir", "von", "über"}


def _tokens(text: str) -> set[str]:
    return {t.strip("?.!,").lower() for t in text.split()} - STOP


def answer(db: Session, message: str, session_id: str) -> tuple[str, list[str]]:
    q = _tokens(message)
    candidates: list[tuple[int, str, str]] = []
    for p in db.scalars(select(Project)):
        score = len(q & _tokens(f"{p.title} {p.description} {p.tech_stack}"))
        if score:
            candidates.append((score, p.slug, f"{p.title}: {p.description} Stack: {p.tech_stack}."))
    for e in db.scalars(select(Experience)):
        score = len(q & _tokens(f"{e.title} {e.organisation} {e.description}"))
        if score:
            candidates.append((score, e.slug,
                               f"{e.title} — {e.organisation} ({e.period_label}). {e.description}"))
    if q & {"skill", "skills", "stack", "technologien", "technologies"}:
        skills = db.scalars(select(Skill).order_by(Skill.category, Skill.sort_order)).all()
        grouped: dict[str, list[str]] = {}
        for s in skills:
            grouped.setdefault(s.category, []).append(s.name)
        text = "; ".join(f"{c}: {', '.join(n)}" for c, n in grouped.items())
        candidates.append((99, "skills", f"Sushants Skills — {text}."))
    candidates.sort(reverse=True)
    top = candidates[:3]
    if top:
        reply = " ".join(c[2] for c in top)
        sources = [c[1] for c in top]
    else:
        reply = ("Dazu habe ich keine bestätigten Angaben. Fragen Sie mich zu EchoDash, "
                 "Paraphraser/RephraseFluxKI, Fin Learn, Skills oder Erfahrung. "
                 "Kontakt: sushantkumarpandey07@gmail.com")
        sources = []
    db.add_all([
        ChatMessage(session_id=session_id, role="user", content=message),
        ChatMessage(session_id=session_id, role="assistant", content=reply,
                    sources=",".join(sources)),
    ])
    db.commit()
    return reply, sources
