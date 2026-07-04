class EmptyInputException(Exception):
    def __init__(self, message="Input question cannot be empty."):
        self.message = message
        super().__init__(self.message)

class RateLimitException(Exception):
    def __init__(self, message="Rate limit exceeded. Please try again later."):
        self.message = message
        super().__init__(self.message)

class APITimeoutException(Exception):
    def __init__(self, message="The API request timed out. Please try again."):
        self.message = message
        super().__init__(self.message)

class LLMServiceException(Exception):
    def __init__(self, message="An error occurred while communicating with the LLM service."):
        self.message = message
        super().__init__(self.message)
