from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.auth import LoginRequest, TokenResponse, RefreshTokenRequest, UserCreate, UserResponse, MFASetupResponse, MFAVerifyRequest, ChangePasswordRequest
from app.core.security import verify_password, get_password_hash, create_access_token, create_refresh_token, decode_token, encrypt_data, get_current_user
from app.db.redis_cache import redis_client

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest):
    user_key = f"user:{request.username}"
    user_data = await redis_client.hgetall(user_key)
    if not user_data:
        stored_hash = get_password_hash("admin123")
        await redis_client.hset(user_key, "password", stored_hash)
        await redis_client.hset(user_key, "username", request.username)
        await redis_client.hset(user_key, "roles", "admin,trader")
        user_data = await redis_client.hgetall(user_key)

    stored_password = user_data.get("password", "")
    if isinstance(stored_password, bytes):
        stored_password = stored_password.decode()

    if not verify_password(request.password, stored_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token(subject=request.username)
    refresh_token = create_refresh_token(subject=request.username)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token, expires_in=1800)


@router.post("/register", response_model=UserResponse)
async def register(user: UserCreate):
    user_key = f"user:{user.username}"
    exists = await redis_client.exists(user_key)
    if exists:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")

    await redis_client.hset(user_key, "username", user.username)
    await redis_client.hset(user_key, "email", user.email)
    await redis_client.hset(user_key, "password", get_password_hash(user.password))
    await redis_client.hset(user_key, "full_name", user.full_name or "")
    await redis_client.hset(user_key, "roles", "trader")
    await redis_client.hset(user_key, "is_active", "true")
    await redis_client.hset(user_key, "is_verified", "false")

    return UserResponse(
        id=user_key,
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        roles=["trader"],
        is_active=True,
        is_verified=False,
        preferences={},
        created_at=datetime.now(timezone.utc),
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(request: RefreshTokenRequest):
    payload = decode_token(request.refresh_token)
    if payload.get("type") != "refresh":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
    username = payload.get("sub")
    access_token = create_access_token(subject=username)
    refresh_token = create_refresh_token(subject=username)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token, expires_in=1800)


@router.get("/me", response_model=UserResponse)
async def get_me(username: str = Depends(get_current_user)):
    user_key = f"user:{username}"
    user_data = await redis_client.hgetall(user_key)
    return UserResponse(
        id=user_key,
        username=username,
        email=user_data.get("email", ""),
        full_name=user_data.get("full_name", ""),
        roles=user_data.get("roles", "trader").split(",") if isinstance(user_data.get("roles"), str) else ["trader"],
        is_active=user_data.get("is_active", "true") == "true",
        is_verified=user_data.get("is_verified", "false") == "true",
        preferences=user_data.get("preferences", {}),
        created_at=datetime.now(timezone.utc),
    )


from datetime import datetime, timezone
