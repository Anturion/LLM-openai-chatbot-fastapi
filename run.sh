#!/bin/bash

echo "Starting LLM Integration API with Granian..."

# Ejecutar el servidor usando uv
uv run granian --interface asgi --reload src.main:app
