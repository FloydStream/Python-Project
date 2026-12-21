import unittest
from pathlib import Path

import main


class GameTests(unittest.TestCase):
    def test_datasets(self):
        for mode in ("noob", "expert"):
            players = main.load_players(mode)
            self.assertTrue(players)
            for player in players:
                self.assertTrue({"name", "country", "team", "birth_year", "role", "majapp"} <= player.keys())

    def test_exact_match(self):
        player = main.load_players()[0]
        result = main.compare_players(player, player)
        for field in ("country", "age", "majapp"):
            self.assertEqual(result[field]["status"], "exact")
        for field in ("name", "team", "role"):
            self.assertTrue(result[field][1])

    def test_resources(self):
        root = Path(__file__).parent
        for name in ("begin.png", "heart_full.png", "heart_empty.png"):
            self.assertTrue((root / "image" / name).is_file())
        self.assertTrue(list((root / "flags").glob("*.png")))

    def test_lookup(self):
        players = main.load_players("noob")
        self.assertEqual(main.get_player_by_name(players, " DONK ")["name"], "donk")


if __name__ == "__main__":
    unittest.main()
