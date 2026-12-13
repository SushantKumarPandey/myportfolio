from pydantic import BaseModel, Field

class ProjectOut(BaseModel):
    id: int; slug: str; title: str; description: str
    role: str | None = None; tech_stack: list[str] = []
    repo_url: str | None = None; featured: bool = False
    model_config = {"from_attributes": True}

class ExperienceOut(BaseModel):
    id: int; slug: str; title: str; organisation: str
    location: str | None = None; period_label: str; description: str = ""
    model_config = {"from_attributes": True}

class SkillOut(BaseModel):
    id: int; category: str; name: str
    model_config = {"from_attributes": True}

class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=1000)
    session_id: str = Field(default="anonymous", max_length=64)

class ChatOut(BaseModel):
    answer: str; sources: list[str] = []

class ContactIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: str = Field(min_length=3, max_length=200)
    message: str = Field(min_length=1, max_length=4000)
