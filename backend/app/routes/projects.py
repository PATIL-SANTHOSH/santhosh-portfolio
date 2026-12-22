from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field

from app.database import get_supabase
from app.security import require_admin

router = APIRouter(prefix="/projects", tags=["projects"])


class ProjectInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=2, max_length=140)
    slug: str = Field(min_length=2, max_length=160, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    description: str = Field(min_length=10, max_length=10000)
    short_description: str = Field(default="", max_length=300)
    category_id: str | None = None
    technologies: list[str] = Field(default_factory=list)
    thumbnail_url: str | None = None
    github_url: str | None = None
    demo_url: str | None = None
    featured: bool = False
    status: Literal["draft", "published"] = "draft"
    display_order: int = 0


class ProjectUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, min_length=2, max_length=140)
    slug: str | None = Field(default=None, min_length=2, max_length=160, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    description: str | None = Field(default=None, min_length=10, max_length=10000)
    short_description: str | None = Field(default=None, max_length=300)
    category_id: str | None = None
    technologies: list[str] | None = None
    thumbnail_url: str | None = None
    github_url: str | None = None
    demo_url: str | None = None
    featured: bool | None = None
    status: Literal["draft", "published"] | None = None
    display_order: int | None = None


@router.get("")
def list_projects():
    return (
        get_supabase()
        .table("projects")
        .select("*, categories(name)")
        .eq("status", "published")
        .order("display_order")
        .execute()
        .data
    )


@router.get("/admin")
def list_all_projects(_=Depends(require_admin)):
    return get_supabase().table("projects").select("*").order("display_order").execute().data


@router.post("", status_code=status.HTTP_201_CREATED)
def create_project(payload: ProjectInput, _=Depends(require_admin)):
    result = get_supabase().table("projects").insert(payload.model_dump()).execute()
    return result.data


@router.patch("/{project_id}")
def update_project(project_id: str, payload: ProjectUpdate, _=Depends(require_admin)):
    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=422, detail="Provide at least one project field to update.")
    result = get_supabase().table("projects").update(updates).eq("id", project_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Project not found.")
    return result.data


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: str, _=Depends(require_admin)):
    result = get_supabase().table("projects").delete().eq("id", project_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Project not found.")
    return None
