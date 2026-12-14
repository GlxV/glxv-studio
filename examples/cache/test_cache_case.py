import unittest
from concurrent.futures import ThreadPoolExecutor

from cache_case import read


class CacheReadTests(unittest.TestCase):
    def test_expiration_before_value_lookup(self):
        # Finish the writer's removal before either implementation fetches the value.
        class ExpiringDict(dict):
            def __getitem__(self, key):
                writer.submit(self.pop, key).result(timeout=5)
                return super().__getitem__(key)

            def get(self, key, default=None):
                writer.submit(self.pop, key).result(timeout=5)
                return super().get(key, default)

        cache = ExpiringDict(k=None)
        with ThreadPoolExecutor(max_workers=1) as writer:
            result = read(cache, "k")
        self.assertEqual(cache, {})
        self.assertEqual(result, (False, None))

    def test_present_none(self):
        self.assertEqual(read({"k": None}, "k"), (True, None))

    def test_missing(self):
        self.assertEqual(read({}, "k"), (False, None))

    def test_hit_preserves_value(self):
        for value in (False, 0, "", object()):
            with self.subTest(value=value):
                cache = {"k": value}
                found, actual = read(cache, "k")
                self.assertIs(found, True)
                self.assertIs(actual, value)
                self.assertIs(cache["k"], value)


if __name__ == "__main__":
    unittest.main()
