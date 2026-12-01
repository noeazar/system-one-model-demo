"""Connection settings, loaded from the environment."""

import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = "http://localhost:1234"
ENDPOINT = f"{BASE_URL}/v1/systemone"
MODEL = os.environ.get("LMSTUDIO_MODEL", "PASTE_YOUR_LM_STUDIO_MODEL_IDENTIFIER_HERE")
REQUEST_TIMEOUT_SECONDS = 120
