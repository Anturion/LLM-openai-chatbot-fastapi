# Small AI Chatbot Task (OpenAI API)

This is a single REST endpoint that wraps an LLM (OpenAI) for a basic customer-support Q&A, built with FastAPI and following Clean Architecture & SOLID principles.

## Features
- Clean Architecture (Domain, Application, Infrastructure, Presentation)
- Integrates with OpenAI's Chat Completions API
- Proper error handling (Rate Limits, Timeouts, Empty Inputs)
- Environment-based configuration
- Pydantic for input validation

## Setup and Run Steps

1. **Install `uv`**:
   If you don't have `uv` installed, you can install it following the [official instructions](https://docs.astral.sh/uv/getting-started/installation/):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   # Or on Windows using PowerShell:
   # powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. **Sync the project dependencies**:
   Run `uv sync` to automatically create a virtual environment, install Python 3.13 (if missing), and install all dependencies defined in `pyproject.toml`.
   ```bash
   uv sync
   ```

3. **Environment Variables**:
   Update the `.env` file with your actual OpenAI API Key:
   ```env
   OPENAI_API_KEY=sk-your-real-api-key-here
   ```

4. **Run the API with Granian**:
   You can easily start the ASGI server in development mode (with auto-reload) using the provided bash script:
   ```bash
   bash run.sh
   ```
   *Alternatively, you can run it manually with: `uv run granian --interface asgi --reload src.main:app`*

5. **Test the Endpoint**:
   You can access the auto-generated Swagger UI at `http://127.0.0.1:8000/docs` and test the `/api/v1/chat` endpoint.
   
   Or using cURL:
   ```bash
   curl -X 'POST' \
     'http://127.0.0.1:8000/api/v1/chat' \
     -H 'accept: application/json' \
     -H 'Content-Type: application/json' \
     -d '{
     "question": "How do I reset my password?"
   }'
   ```
