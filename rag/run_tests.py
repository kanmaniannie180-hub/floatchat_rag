"""List available Gemini models."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from rag import llm_client

if not llm_client.is_configured():
    sys.exit(llm_client.NOT_CONFIGURED)

for name in llm_client.list_models():
    print(name)
