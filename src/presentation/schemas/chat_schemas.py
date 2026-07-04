from pydantic import BaseModel, Field

class ChatRequestSchema(BaseModel):
    question: str = Field(..., min_length=1, description="The user's question for customer support.")

class ChatResponseSchema(BaseModel):
    answer: str
