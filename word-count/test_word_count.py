"""Run with: python -m unittest (in this folder)"""
import unittest

from word_count import count, duration


class Tests(unittest.TestCase):
    def test_word_count(self):
        result = count("Don't stop. It's 3.5 km!\n\nA well-known road")
        self.assertEqual(result["sentences"], 2)
        self.assertEqual(result["paragraphs"], 2)
        self.assertEqual(count("one two-three don't")["words"], 3)
        self.assertEqual(count("नमस्ते दुनिया - 3.5")["words"], 3)
        self.assertEqual(count("")["sentences"], 0)
        self.assertEqual(duration(195, 130), "1 min 30 s")


if __name__ == "__main__":
    unittest.main()
