import unittest
from unittest.mock import patch

from . import activities


class GetActivitiesDifficultyTests(unittest.TestCase):
    def test_level_filter_includes_unclassified_activities(self):
        for difficulty in ("Beginner", "Intermediate", "Advanced"):
            with self.subTest(difficulty=difficulty):
                with patch.object(activities.activities_collection, "find", return_value=[]) as find:
                    activities.get_activities(difficulty=difficulty)

                self.assertEqual(
                    find.call_args.args[0],
                    {
                        "$or": [
                            {"difficulty": difficulty},
                            {"difficulty": {"$in": [None]}},
                        ]
                    },
                )

    def test_all_filter_only_includes_unclassified_activities(self):
        with patch.object(activities.activities_collection, "find", return_value=[]) as find:
            activities.get_activities(difficulty="all")

        self.assertEqual(find.call_args.args[0], {"difficulty": {"$in": [None]}})

    def test_omitted_filter_does_not_limit_activities(self):
        with patch.object(activities.activities_collection, "find", return_value=[]) as find:
            activities.get_activities()

        self.assertEqual(find.call_args.args[0], {})


if __name__ == "__main__":
    unittest.main()
