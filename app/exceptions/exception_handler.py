from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import (
    InvalidPriorityException,
    InvalidChannelException,
    UserNotFoundException,
    NotificationNotFoundException,
    RateLimitExceededException,
)


async def invalid_priority_handler(
    request: Request,
    exc: InvalidPriorityException,
):
    return JSONResponse(
        status_code=400,
        content={"error": str(exc)}
    )


async def invalid_channel_handler(
    request: Request,
    exc: InvalidChannelException,
):
    return JSONResponse(
        status_code=400,
        content={"error": str(exc)}
    )


async def user_not_found_handler(
    request: Request,
    exc: UserNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={"error": str(exc)}
    )


async def notification_not_found_handler(
    request: Request,
    exc: NotificationNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={"error": str(exc)}
    )

async def rate_limit_handler(
    request: Request,
    exc: RateLimitExceededException,
):
    return JSONResponse(
        status_code=429,
        content={
            "error": str(exc)
        }
    )