import unittest
import app

class Tests(unittest.TestCase):
    def test_active_mapping(self):
        self.assertEqual(app.levels([False,True,True]),[0,1,1])
        self.assertEqual(app.levels([False,True],active_low=True),[1,0])
        with self.assertRaises(ValueError):
            app.levels([1])

if __name__ == "__main__":
    unittest.main()
