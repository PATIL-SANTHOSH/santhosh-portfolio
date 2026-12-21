from fastapi import APIRouter, Depends, HTTPException
from app.database import get_supabase
from app.security import require_admin

router = APIRouter(tags=["portfolio content"])

@router.get("/categories")
def categories():
    return get_supabase().table("categories").select("*").order("display_order").execute().data

@router.post("/categories", status_code=201)
def add_category(payload: dict, _=Depends(require_admin)):
    if not payload.get("name") or not payload.get("slug"):
        raise HTTPException(422, "name and slug are required")
    return get_supabase().table("categories").insert(payload).execute().data

@router.patch("/categories/{item_id}")
def edit_category(item_id: str, payload: dict, _=Depends(require_admin)):
    return get_supabase().table("categories").update(payload).eq("id", item_id).execute().data

@router.delete("/categories/{item_id}", status_code=204)
def remove_category(item_id: str, _=Depends(require_admin)):
    get_supabase().table("categories").delete().eq("id", item_id).execute()

@router.get("/skills")
def skills():
    return get_supabase().table("skills").select("*").order("display_order").execute().data

@router.post("/skills", status_code=201)
def add_skill(payload: dict, _=Depends(require_admin)):
    if not payload.get("name"):
        raise HTTPException(422, "name is required")
    return get_supabase().table("skills").insert(payload).execute().data

@router.patch("/skills/{item_id}")
def edit_skill(item_id: str, payload: dict, _=Depends(require_admin)):
    return get_supabase().table("skills").update(payload).eq("id", item_id).execute().data

@router.delete("/skills/{item_id}", status_code=204)
def remove_skill(item_id: str, _=Depends(require_admin)):
    get_supabase().table("skills").delete().eq("id", item_id).execute()

@router.get("/profile")
def profile():
    result = get_supabase().table("profile").select("*").limit(1).execute()
    return result.data[0] if result.data else {}

@router.put("/profile")
def save_profile(payload: dict, _=Depends(require_admin)):
    existing = get_supabase().table("profile").select("id").limit(1).execute().data
    if existing:
        return get_supabase().table("profile").update(payload).eq("id", existing[0]["id"]).execute().data
    return get_supabase().table("profile").insert(payload).execute().data

@router.post("/contact", status_code=201)
def contact(payload: dict):
    if not all(payload.get(key) for key in ("name", "email", "message")):
        raise HTTPException(422, "name, email and message are required")
    safe = {key: payload[key] for key in ("name", "email", "message")}
    return get_supabase().table("contact_messages").insert(safe).execute().data

@router.get("/messages")
def messages(_=Depends(require_admin)):
    return get_supabase().table("contact_messages").select("*").order("created_at", desc=True).execute().data

@router.patch("/messages/{item_id}")
def update_message(item_id: str, payload: dict, _=Depends(require_admin)):
    if set(payload) - {"is_read"}:
        raise HTTPException(422, "Only is_read can be updated.")
    return get_supabase().table("contact_messages").update(payload).eq("id", item_id).execute().data

@router.delete("/messages/{item_id}", status_code=204)
def delete_message(item_id: str, _=Depends(require_admin)):
    get_supabase().table("contact_messages").delete().eq("id", item_id).execute()
