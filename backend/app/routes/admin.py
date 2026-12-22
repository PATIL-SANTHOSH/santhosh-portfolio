from fastapi import APIRouter, Depends

from app.security import require_admin

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/me")
def admin_me(user=Depends(require_admin)):
    """Validate the current session and confirm administrator access."""
    return {"id": user.id, "email": user.email, "is_admin": True}
