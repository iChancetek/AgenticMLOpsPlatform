from fastapi import APIRouter

router = APIRouter()

@router.post("/login")
def login():
    """
    Firebase Auth handles validation, but this serves as a backend check / RBAC token issuer.
    """
    return {"token": "firebase_mock_jwt", "role": "admin"}

@router.get("/me")
def get_current_user():
    return {"user": "chancellor", "email": "chancellor@example.com", "role": "admin"}
