
import unittest
from unittest.mock import patch, Mock

from kisi_connector import KisiConnector


class TestKisiConnector(unittest.TestCase):

    @patch("kisi_connector.requests.get")
    def test_get_users(self, mock_get):

        mock_response = Mock()

        mock_response.json.return_value = [
            {
                "id": 101,
                "name": "John"
            },
            {
                "id": 102,
                "name": "Smith"
            }
        ]

        mock_get.return_value = mock_response

        connector = KisiConnector(api_key="test_api_key")

        users = connector.get_users()

        self.assertEqual(len(users), 2)
        self.assertEqual(users[0]["name"], "John")

        mock_get.assert_called_once()


if __name__ == "__main__":
    unittest.main()
