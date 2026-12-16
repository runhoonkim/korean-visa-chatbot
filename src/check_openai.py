import os
from pathlib import Path

from dotenv import load_dotenv, dotenv_values
from openai import OpenAI


def check_openai():
    """Diagnose environment loading and test OpenAI embedding generation."""

    # Locate the .env file in the project root, regardless of working directory.
    project_root = Path(__file__).resolve().parents[1]
    env_path = project_root / ".env"

    print("Project root:", project_root)
    print(".env exists:", env_path.exists())

    # Read the key directly from the project .env file.
    dotenv_key = dotenv_values(env_path).get("OPENAI_API_KEY")

    # Load the project .env and explicitly prioritize its values.
    load_dotenv(dotenv_path=env_path, override=True)

    api_key = os.getenv("OPENAI_API_KEY")

    print("Key exists in .env:", bool(dotenv_key))
    print("Key exists in environment:", bool(api_key))

    # Compare values without revealing the secret.
    print("Keys match:", dotenv_key == api_key)

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing.")

    # Initialize the OpenAI client.
    client = OpenAI(api_key=api_key)

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input="Korean visa chatbot test",
    )

    print("API connection successful!")
    print("Embedding dimensions:", len(response.data[0].embedding))


if __name__ == "__main__":
    check_openai()