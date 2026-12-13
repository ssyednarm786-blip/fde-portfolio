import unittest
from main import Game

class T(unittest.TestCase):
    def test_rejects_cheating(self):
        g = Game()
        self.assertTrue(g.act("p", "harvest", 0))
        self.assertFalse(g.act("p", "harvest", 1))
        self.assertFalse(g.act("p", "give_me_gold", 9))
        self.assertTrue(g.act("p", "harvest", 5))
        self.assertEqual(g.coins["p"], 20)


if __name__ == "__main__":
    unittest.main()
