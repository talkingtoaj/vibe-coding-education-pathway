import unittest

from check_links import LESSON_REF, title_matches


class LessonRefTest(unittest.TestCase):
    def test_lowercase_words_after_a_lesson_are_not_a_title(self):
        self.assertEqual(LESSON_REF.findall("lesson 9 (they install grill-me)"), [("9", "", "")])
        self.assertEqual(LESSON_REF.findall("lesson 9: say skills are typed"), [("9", "", "")])

    def test_capitalised_title_is_read(self):
        self.assertEqual(LESSON_REF.findall("Stage 3 (Spec Writing)"), [("3", "", "Spec Writing")])
        self.assertEqual(LESSON_REF.findall("stage 7b: Data Ownership"), [("7", "b", "Data Ownership")])

    def test_short_title_matches_when_its_words_are_in_the_heading(self):
        self.assertTrue(title_matches("Skills", "AI Skills"))
        self.assertTrue(title_matches("Second Brain", "Teaching: The Second Brain"))
        self.assertFalse(title_matches("Testing", "Comprehension Debt"))


if __name__ == "__main__":
    unittest.main()
