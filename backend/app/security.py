from fastapi import Depends, Header, HTTPException
from app.config import get_settings
from app.database import get_supabase

def require_admin(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="A valid Supabase access token is required.")
    token = authorization.removeprefix("Bearer ").strip()
    try:
        user_response = get_supabase().auth.get_user(token)
        user = user_response.user
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired access token.")
    settings = get_settings()
    if not settings.admin_user_id or user.id != settings.admin_user_id:
        raise HTTPException(status_code=403, detail="This account is not allowed to administer the portfolio.")
    return user
