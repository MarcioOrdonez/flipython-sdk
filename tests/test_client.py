from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

# Allow tests to import the package directly from the src layout.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from flipython_sdk import Client


class TestClient(unittest.TestCase):
    def test_init_sets_auth_header_when_api_key_is_provided(self) -> None:
        client = Client(base_url="https://api.example.com", api_key="secret")

        self.assertEqual(client.base_url, "https://api.example.com")
        self.assertEqual(client.api_key, "secret")
        self.assertEqual(client._client.base_url, "https://api.example.com")
        self.assertEqual(client._client.timeout.connect, 2.0)
        self.assertEqual(client._client.headers["Authorization"], "Bearer secret")

    def test_init_does_not_set_auth_header_when_api_key_is_missing(self) -> None:
        client = Client(base_url="https://api.example.com")

        self.assertEqual(client.base_url, "https://api.example.com")
        self.assertIsNone(client.api_key)
        self.assertNotIn("Authorization", client._client.headers)

    def test_is_enabled_posts_expected_payload_and_returns_enabled_value(self) -> None:
        client = Client(base_url="https://api.example.com")
        mock_response = Mock()
        mock_response.raise_for_status = Mock()
        mock_response.json.return_value = {"enabled": True}

        client._client = Mock()
        client._client.post.return_value = mock_response

        result = client.is_enabled("new-homepage")

        self.assertTrue(result)
        client._client.post.assert_called_once_with(
            "/feature-flags/by-key",
            json={"key": "new-homepage"},
        )
        mock_response.raise_for_status.assert_called_once_with()

    def test_is_enabled_propagates_raise_for_status_errors(self) -> None:
        client = Client(base_url="https://api.example.com")
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = RuntimeError("request failed")

        client._client = Mock()
        client._client.post.return_value = mock_response

        with self.assertRaises(RuntimeError):
            client.is_enabled("flag-key")


if __name__ == "__main__":
    unittest.main()
