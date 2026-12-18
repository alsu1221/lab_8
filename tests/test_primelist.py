import time
import unittest

from primelist import prime_list


class TestPrimeList(unittest.TestCase):
    # --- 1. Функция возвращает простые числа ---

    def test_returns_primes(self):
        self.assertEqual(prime_list(2, 30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_one_is_not_prime(self):
        self.assertEqual(prime_list(1, 2), [2])

    def test_no_primes_in_range(self):
        self.assertEqual(prime_list(24, 28), [])

    def test_one_to_one(self):
        self.assertEqual(prime_list(1, 1), [])

    # --- 2. Границы диапазона включаются, если они простые ---

    def test_lower_bound_included(self):
        self.assertEqual(prime_list(7, 10), [7])

    def test_upper_bound_included(self):
        self.assertEqual(prime_list(8, 11), [11])

    def test_both_bounds_equal_prime(self):
        self.assertEqual(prime_list(5, 5), [5])

    def test_not_prime_bounds_excluded(self):
        self.assertEqual(prime_list(4, 10), [5, 7])

    # --- 3. Проверка входных параметров ---

    def test_a_is_zero(self):
        with self.assertRaises(ValueError) as cm:
            prime_list(0, 10)
        self.assertEqual(str(cm.exception), "A must be a natural number")

    def test_a_is_negative(self):
        with self.assertRaises(ValueError) as cm:
            prime_list(-5, 10)
        self.assertEqual(str(cm.exception), "A must be a natural number")

    def test_b_is_zero(self):
        with self.assertRaises(ValueError) as cm:
            prime_list(1, 0)
        self.assertEqual(str(cm.exception), "B must be a natural number")

    def test_b_is_negative(self):
        with self.assertRaises(ValueError) as cm:
            prime_list(1, -3)
        self.assertEqual(str(cm.exception), "B must be a natural number")

    def test_b_less_than_a(self):
        with self.assertRaises(ValueError) as cm:
            prime_list(30, 10)
        self.assertEqual(str(cm.exception), "B must not be less than A")

    def test_a_reported_first_if_both_invalid(self):
        with self.assertRaises(ValueError) as cm:
            prime_list(0, 0)
        self.assertEqual(str(cm.exception), "A must be a natural number")

    def test_a_is_not_integer(self):
        with self.assertRaises(TypeError) as cm:
            prime_list(1.5, 10)
        self.assertEqual(str(cm.exception), "A must be an integer")

    def test_b_is_not_integer(self):
        with self.assertRaises(TypeError) as cm:
            prime_list(1, "10")
        self.assertEqual(str(cm.exception), "B must be an integer")

    # --- 4. Производительность ---

    def test_performance_five_digit_primes(self):
        start = time.perf_counter()
        result = prime_list(10000, 99999)
        elapsed = time.perf_counter() - start

        self.assertEqual(len(result), 8363)
        self.assertLess(elapsed, 0.1, f"Слишком медленно: {elapsed:.3f} с")


if __name__ == "__main__":
    unittest.main()
