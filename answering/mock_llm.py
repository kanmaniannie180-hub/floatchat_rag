"""Stands in for rag.llm_client when no live call was asked for. Sends nothing."""
import json

BANNER = "MOCK LLM: no model was called and no reply below is real. Use --live for real calls."


class MockLlm:
    def is_configured(self):
        return True

    def generate(self, prompt):
        if "<evidence>\n" not in prompt:            # a planner prompt
            return json.dumps({"decline": "mock"})
        cite = prompt.split("<evidence>\n", 1)[1]
        cite = cite[1:cite.index("]")]
        return json.dumps({"insufficient": False, "sentences": [
            {"text": "MOCK answer, not written by a model.", "cites": [cite]}]})
