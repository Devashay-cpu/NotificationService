from pydantic import BaseModel

class PreferenceCreate(BaseModel):
    email_enabled: bool = True
    sms_enabled: bool = True
    push_enabled: bool = True


class PreferenceResponse(BaseModel):
    id: int
    user_id: int
    email_enabled: bool
    sms_enabled: bool
    push_enabled: bool

    class Config:
        from_attributes = True