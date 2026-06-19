from fastapi import HTTPException

TOKEN = "TOKEN123"

def get_auth_token(token: str) -> bool:
    if token == TOKEN:
        return True
    else:
        raise HTTPException(status_code=401, detail="Unauthorized")