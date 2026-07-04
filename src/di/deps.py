import os
from typing import Annotated
from fastapi import Depends
from src.application.interfaces.llm_service import LLMService
from src.infrastructure.services.openai_service import OpenAIService
from src.application.use_cases.generate_answer_use_case import GenerateAnswerUseCase

def get_llm_service() -> LLMService:
    """Provides an instance of the LLMService implementation.
    
    Returns:
        LLMService: A fully configured instance of OpenAIService.
    """
    return OpenAIService(
        api_key=os.getenv("OPENAI_API_KEY", ""),
        model=os.getenv("LLM_MODEL", "gpt-3.5-turbo"),
        temperature=float(os.getenv("LLM_TEMPERATURE", 0.7)),
        max_tokens=int(os.getenv("LLM_MAX_TOKENS", 150)),
        system_prompt=os.getenv("SYSTEM_PROMPT", "You are a helpful customer support assistant.")
    )

LLMServiceDep = Annotated[LLMService, Depends(get_llm_service)]

def get_generate_answer_use_case(
    llm_service: LLMServiceDep
) -> GenerateAnswerUseCase:
    """Provides an instance of the GenerateAnswerUseCase.
    
    Args:
        llm_service (LLMServiceDep): The injected LLM service dependency.
        
    Returns:
        GenerateAnswerUseCase: A configured instance of the use case.
    """
    return GenerateAnswerUseCase(llm_service=llm_service)

UseCaseDep = Annotated[GenerateAnswerUseCase, Depends(get_generate_answer_use_case)]
