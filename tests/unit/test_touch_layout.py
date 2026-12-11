from __future__ import annotations
import unittest
from tools.input.validate_touch_layout import validate_layout

class TouchLayoutTests(unittest.TestCase):
    def layout(self):
        return {
            "schema_version":1,"coordinate_space":"normalized_0_to_1",
            "controls":[{"id":"move","kind":"stick","x":0.2,"y":0.7,"diameter":0.2,"opacity":0.8,"mode":"on_foot"}]
        }

    def test_valid_layout(self):
        self.assertEqual(validate_layout(self.layout()), [])

    def test_rejects_duplicate_ids_and_out_of_range_values(self):
        layout=self.layout()
        layout["controls"].append({"id":"move","kind":"button","x":1.5,"y":0.7,"diameter":0.2,"opacity":1.2,"mode":"boat"})
        errors=validate_layout(layout)
        self.assertTrue(any("duplicate" in error for error in errors))
        self.assertTrue(any(".x" in error for error in errors))
        self.assertTrue(any(".opacity" in error for error in errors))
        self.assertTrue(any(".mode" in error for error in errors))

if __name__ == "__main__":
    unittest.main()
