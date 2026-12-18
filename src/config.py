
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read application configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-6-luna")
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)

# Validate configuration
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing!")

print("Configuration loaded successfully!")
print(f"Chat Model: {MODEL_NAME}")
print(f"Embedding Model: {EMBEDDING_MODEL}")
