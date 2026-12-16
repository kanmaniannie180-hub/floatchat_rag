"""LLM behaviour with mocks only: no key, no network, no Gemini calls."""
import unittest
from unittest import mock

from rag import llm_client


class LlmClientTest(unittest.TestCase):
    def test_missing_key_returns_message_without_creating_a_client(self):
        with mock.patch.object(llm_client, "_api_key", return_value=None), \
             mock.patch.object(llm_client, "_client") as client:
            self.assertEqual(llm_client.generate("prompt"), llm_client.NOT_CONFIGURED)
            with self.assertRaises(RuntimeError):
                llm_client.list_models()
        client.assert_not_called()

    def test_generate_sends_configured_model_and_returns_text(self):
        with mock.patch.object(llm_client, "is_configured", return_value=True), \
             mock.patch.object(llm_client, "_client") as client:
            call = client.return_value.models.generate_content
            call.return_value.text = "mocked answer"
            self.assertEqual(llm_client.generate("prompt"), "mocked answer")
        call.assert_called_once_with(model=llm_client.GEMINI_MODEL, contents="prompt")


if __name__ == "__main__":
    unittest.main()
