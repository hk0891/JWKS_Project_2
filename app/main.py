import time
import jwt
from fastapi import FastAPI, HTTPException, Depends, Query

from app.db import init_db, insert_key, get_valid_key, get_expired_key, get_all_valid_keys
from app.crypto_utils import generate_private_key, private_to_pem, load_private_key, public_to_jwk
from app.auth import get_creds

app = FastAPI()

@app.on_event("startup")
def setup():
    init_db()
    now = int(time.time())

    expired_key = generate_private_key()
    insert_key(private_to_pem(expired_key), now - 3600)

    valid_key = generate_private_key()
    insert_key(private_to_pem(valid_key), now + 3600)

@app.get("/.well-known/jwks.json")
def jwks():
    now = int(time.time())
    rows = get_all_valid_keys(now)

    keys = []
    for row in rows:
        private = load_private_key(row["key"])
        public = private.public_key()
        keys.append(public_to_jwk(public, row["kid"]))

    return {"keys": keys}

@app.post("/auth")
def auth(expired: str = Query(default=None), creds=Depends(get_creds)):
    username, password = creds

    if not username or not password:
        raise HTTPException(status_code=401, detail="Missing credentials")

    now = int(time.time())

    if expired:
        row = get_expired_key(now)
    else:
        row = get_valid_key(now)

    if not row:
        raise HTTPException(status_code=500, detail="No key found")

    private = load_private_key(row["key"])

    payload = {
        "sub": username,
        "iat": now,
        "exp": row["exp"]
    }

    token = jwt.encode(
        payload,
        private,
        algorithm="RS256",
        headers={"kid": str(row["kid"])}
    )

    return {"token": token}
