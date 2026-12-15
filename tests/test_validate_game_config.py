"""Tests for examples/validate_game_config.py (stdlib unittest)."""

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "examples"))

from validate_game_config import load_config, validate  # noqa: E402

SAMPLE = Path(__file__).resolve().parent.parent / "examples" / "sample_config.json"


class ValidateGameConfigTest(unittest.TestCase):
    def setUp(self):
        self.config = load_config(SAMPLE)

    def test_sample_config_is_clean(self):
        errors, warnings = validate(self.config)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_duplicate_id_is_an_error(self):
        config = copy.deepcopy(self.config)
        config["items"].append(dict(config["items"][0]))
        errors, _ = validate(config)
        self.assertTrue(any("duplicate id" in e for e in errors), errors)

    def test_broken_reference_is_an_error(self):
        config = copy.deepcopy(self.config)
        config["enemies"][0]["drops"] = ["does_not_exist"]
        errors, _ = validate(config)
        self.assertTrue(any("unknown items id" in e for e in errors), errors)

    def test_negative_value_is_an_error(self):
        config = copy.deepcopy(self.config)
        config["enemies"][0]["hp"] = -5
        errors, _ = validate(config)
        self.assertTrue(any("must not be negative" in e for e in errors), errors)

    def test_missing_id_is_an_error(self):
        config = copy.deepcopy(self.config)
        del config["skills"][0]["id"]
        errors, _ = validate(config)
        self.assertTrue(any("missing 'id'" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
