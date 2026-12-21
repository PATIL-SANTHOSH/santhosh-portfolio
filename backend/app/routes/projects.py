from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, HttpUrl
from app.database import get_supabase
from app.security import require_admin

router = APIRouter(prefix="/projects", tags=["projects"])

class ProjectInput(BaseModel):
    title: str = Field(min_length=2, max_length=140)
    slug: str = Field(min_length=2, max_length=160)
    description: str = Field(min_length=10)
    short_description: str = ""
    category_id: str | None = None
    technologies: list[str] = []
    thumbnail_url: str | None = None
    github_url: str | None = None
    demo_url: str | None = None
    featured: bool = False
    status: str = "draft"
    display_order: int = 0

@router.get("")
def list_projects():
    return get_supabase().table("projects").select("*, categories(name)").eq("status", "published").order("display_order").execute().data

@router.get("/admin")
def list_all_projects(_=Depends(require_admin)):
    return get_supabase().table("projects").select("*").order("display_order").execute().data

@router.post("", status_code=201)
def create_project(payload: ProjectInput, _=Depends(require_admin)):
    if payload.status not in {"draft", "published"}:
        raise HTTPException(422, "status must be draft or published")
    return get_supabase().table("projects").insert(payload.model_dump()).execute().data

@router.patch("/{project_id}")
def update_project(project_id: str, payload: dict, _=Depends(require_admin)):
    allowed = set(ProjectInput.model_fields)
    if not payload or set(payload) - allowed:
        raise HTTPException(422, "Invalid or empty project update.")
    return get_supabase().table("projects").update(payload).eq("id", project_id).execute().data

@router.delete("/{project_id}", status_code=204)
def delete_project(project_id: str, _=Depends(require_admin)):
    get_supabase().table("projects").delete().eq("id", project_id).execute()
