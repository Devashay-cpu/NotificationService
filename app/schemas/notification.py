from pydantic import BaseModel


class NotificationCreate(BaseModel):
    user_id: int
    channel: str
    priority: str
    title: str
    message: str


class NotificationResponse(BaseModel):
    id: int
    user_id: int
    channel: str
    priority: str
    title: str
    message: str
    status: str

    class Config:
        from_attributes = True


class BatchNotificationCreate(BaseModel):
    user_ids: list[int]
    channel: str
    priority: str
    title: str
    message: str