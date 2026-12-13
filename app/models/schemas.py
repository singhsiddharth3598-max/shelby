from pydantic import BaseModel, Field, model_validator


class DebateRequest(BaseModel):
    idea: str = Field(min_length=1, max_length=4000)


class DebateResponse(BaseModel):
    conversation_id: int
    idea: str
    original: str
    shadow: str
    synthesis: str
    mode: str


class HealthResponse(BaseModel):
    status: str
    mode: str


class OwnerIdentityRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    preferred_title: str = Field(default="Sir", min_length=1, max_length=30)


class ContactCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    relationship: str | None = Field(default=None, max_length=100)
    preferred_title: str | None = Field(default=None, max_length=30)
    preferred_name: str | None = Field(default=None, max_length=100)


class ContactUpdateRequest(BaseModel):
    relationship: str | None = Field(default=None, max_length=100)
    preferred_title: str | None = Field(default=None, max_length=30)
    preferred_name: str | None = Field(default=None, max_length=100)


class ContactResponse(BaseModel):
    id: int
    name: str
    relationship: str | None
    preferred_title: str | None
    preferred_name: str | None
    created_at: str
    updated_at: str


class AddressResponse(BaseModel):
    name: str
    address: str


class MemorySuggestionResponse(BaseModel):
    id: int
    conversation_id: int | None
    content: str
    category: str
    suggestion_type: str
    target_memory_id: int | None
    status: str
    created_at: str


class MemoryResponse(BaseModel):
    id: int
    content: str
    category: str
    source_conversation_id: int | None
    status: str
    created_at: str
    updated_at: str


class MemoryUpdateRequest(BaseModel):
    content: str | None = Field(
        default=None,
        min_length=1,
        max_length=2000,
    )
    category: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    @model_validator(mode="after")
    def validate_at_least_one_field(self):
        if self.content is None and self.category is None:
            raise ValueError(
                "At least one of content or category must be provided."
            )
        return self
