import json
import tempfile
import unittest
from pathlib import Path

from scripts.generate_episode import FALLBACK, generate_episode, save_episode, validate_episode


class EpisodeValidationTests(unittest.TestCase):
    def test_valid_episode_is_trimmed_and_normalized(self):
        episode = validate_episode({
            "title": "  A title  ", "description": "  A description  ",
            "narration": "  A story  ", "visual_notes": "  A scene  ",
            "hashtags": ["#horror", "", "#shorts"],
        })
        self.assertEqual(episode["title"], "A title")
        self.assertEqual(episode["narration"], "A story")
        self.assertEqual(episode["hashtags"], ["#horror", "#shorts"])

    def test_missing_required_field_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_episode({"title": "Only a title"})

    def test_invalid_hashtags_use_defaults(self):
        episode = dict(FALLBACK)
        episode["hashtags"] = "not-a-list"
        self.assertEqual(validate_episode(episode)["hashtags"], FALLBACK["hashtags"])

    def test_missing_api_key_uses_fallback_without_network(self):
        episode = generate_episode(api_key="")
        self.assertEqual(episode["title"], FALLBACK["title"])
        self.assertEqual(episode["generation"]["provider"], "offline fallback")

    def test_save_episode_writes_all_expected_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            save_episode(FALLBACK, temp_dir)
            output = Path(temp_dir)
            self.assertTrue((output / "episode.json").is_file())
            self.assertTrue((output / "narration.txt").is_file())
            self.assertTrue((output / "title.txt").is_file())
            saved = json.loads((output / "episode.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["title"], FALLBACK["title"])


if __name__ == "__main__":
    unittest.main()
