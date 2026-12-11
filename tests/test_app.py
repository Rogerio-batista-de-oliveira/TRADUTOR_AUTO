import base64
import unittest
from unittest.mock import patch
from app import app


class TranslatorTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        self.payload = {"idioma": "Inglês", "audio": "data:audio/webm;base64," + base64.b64encode(b"mock audio").decode()}

    def test_invalid_json(self):
        self.assertEqual(self.client.post("/traduzir", json=[]).status_code, 400)

    def test_invalid_language(self):
        self.assertEqual(self.client.post("/traduzir", json={**self.payload, "idioma": "unknown"}).status_code, 400)

    def test_invalid_base64(self):
        self.assertEqual(self.client.post("/traduzir", json={**self.payload, "audio": "data:audio/webm;base64,!!!"}).status_code, 400)

    def test_invalid_format(self):
        self.assertEqual(self.client.post("/traduzir", json={**self.payload, "audio": "data:text/plain;base64,YQ=="}).status_code, 400)

    @patch("app.synthesize", return_value="data:audio/mpeg;base64,YQ==")
    @patch("app.translate", return_value="Hello")
    @patch("app.transcribe", return_value="Olá")
    @patch("app.subprocess.run")
    def test_mock_pipeline(self, ffmpeg, transcribe, translate, synthesize):
        response = self.client.post("/traduzir", json=self.payload)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["traduzido"], "Hello")
        synthesize.assert_called_once_with("Hello", "en")
        self.assertTrue(response.json["audio_url"].startswith("data:audio/mpeg;base64,"))
