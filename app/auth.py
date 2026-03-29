from fastapi import Depends, Body
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from typing import Optional

security = HTTPBasic(auto_error=False)

def get_creds(
    creds: Optional[HTTPBasicCredentials] = Depends(security),
    body: Optional[dict] = Body(default=None)
):
    if creds:
        return creds.username, creds.password
    if body:
        return body.get("username"), body.get("password")
    return None, None
