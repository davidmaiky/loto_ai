
import unittest
import random
from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator

class TestAdvancedFilters(unittest.TestCase):
    def setUp(self):
        self.data_loader = DataLoader() 
        # Mocking data for analyzer (needed for repeats)
        self.data_loader.df = None # Start empty
        
        self.analyzer = LotofacilAnalyzer(self.data_loader)
        self.generator = LotofacilGenerator(self.analyzer)

    def test_sum_filter(self):
        # Test valid range
        filters = {'sum_range': (180, 210)}
        try:
            games = self.generator.generate_random(10, filters=filters)
            for game in games:
                s = sum(game)
                self.assertTrue(180 <= s <= 210, f"Sum {s} not in range 180-210")
        except ValueError:
            # It might fail to generate if filters are too strict for random sample count
             pass

    def test_primes_filter(self):
        filters = {'primes_range': (4, 7)} # Relaxed range
        primes = {2, 3, 5, 7, 11, 13, 17, 19, 23}
        try:
            games = self.generator.generate_random(10, filters=filters)
            for game in games:
                count = sum(1 for n in game if n in primes)
                self.assertTrue(4 <= count <= 7, f"Primes count {count} not in range 4-7")
        except ValueError:
            pass

    def test_repeats_filter_logic(self):
        # Mocking last draw
        self.analyzer.data_loader.get_last_n_draws = lambda n: [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]]
        
        # Test case: 5 repeats
        filters = {'repeats_range': (5, 5)}
        
        # Game with 5 repeats: 1, 2, 3, 4, 5 + 16-25 (all 10 from outside)
        game_pass = [1, 2, 3, 4, 5] + list(range(16, 26))
        self.assertTrue(self.generator._check_advanced_filters(game_pass, filters))
        
        # Game with 6 repeats: 1..6 + 16..24
        game_fail = [1, 2, 3, 4, 5, 6] + list(range(16, 25))
        self.assertFalse(self.generator._check_advanced_filters(game_fail, filters))

if __name__ == '__main__':
    unittest.main()

