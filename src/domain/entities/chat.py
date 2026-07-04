from dataclasses import dataclass

@dataclass
class ChatRequest:
    question: str

@dataclass
class ChatResponse:
    answer: str
