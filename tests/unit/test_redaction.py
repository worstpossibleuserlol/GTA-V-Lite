from __future__ import annotations
import unittest
from tools.diagnostics.redact_json_report import redact

class RedactionTests(unittest.TestCase):
    def test_redacts_sensitive_keys_recursively(self):
        original={"device":{"model":"TestPhone","serial":"ABC123"},"logs":[{"token":"secret"}],"safe":4}
        cleaned=redact(original)
        self.assertEqual(cleaned["device"]["serial"],"[REDACTED]")
        self.assertEqual(cleaned["device"]["model"],"TestPhone")
        self.assertEqual(cleaned["logs"][0]["token"],"[REDACTED]")
        self.assertEqual(cleaned["safe"],4)

if __name__ == "__main__":
    unittest.main()
