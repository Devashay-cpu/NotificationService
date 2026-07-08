from fastapi import FastAPI
from app.config.database import Base, engine

# Import all models
from app.models.user import User
from app.models.notification import Notification
from app.models.preference import UserPreference
from app.models.notification_log import NotificationLog
from app.api.preference_api import router as preference_router
from app.api.notification_api import router as notification_router

# Import API router
from app.api.user_api import router as user_router

from app.exceptions.custom_exceptions import (
    InvalidPriorityException,
    InvalidChannelException,
    UserNotFoundException,
    NotificationNotFoundException,
    RateLimitExceededException,
)

from app.exceptions.exception_handler import (
    invalid_priority_handler,
    invalid_channel_handler,
    user_not_found_handler,
    notification_not_found_handler,
    rate_limit_handler,
)

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_exception_handler(
    RateLimitExceededException,
    rate_limit_handler
)
app.add_exception_handler(
    InvalidPriorityException,
    invalid_priority_handler
)

app.add_exception_handler(
    InvalidChannelException,
    invalid_channel_handler
)

app.add_exception_handler(
    UserNotFoundException,
    user_not_found_handler
)

app.add_exception_handler(
    NotificationNotFoundException,
    notification_not_found_handler
)

# 👇 Ye line yahan add karni hai
app.include_router(user_router)

app.include_router(preference_router)

app.include_router(notification_router)
@app.get("/")
def home():
    return {
        "message": "Notification Service Running Successfully"
    }