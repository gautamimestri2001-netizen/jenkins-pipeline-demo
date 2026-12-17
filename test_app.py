import unittest

from app import response_for


class TestApp(unittest.TestCase):
    def test_health(self):
        self.assertEqual(response_for("/health"), (200, {"status": "ok"}))

    def test_unknown_path(self):
        self.assertEqual(response_for("/nope")[0], 404)


if __name__ == "__main__":
    unittest.main()
