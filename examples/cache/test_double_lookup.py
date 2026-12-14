"""An eviction after the snapshot must not force another lookup."""
import unittest
from concurrent.futures import ThreadPoolExecutor
from cache_case import read

class AfterSnapshot(unittest.TestCase):
    def test_expiry_after_fetch(self):
        class Expiring(dict):
            def get(self,key,default=None):
                value=super().get(key,default)
                writer.submit(self.pop,key).result(timeout=5)
                return value
        with ThreadPoolExecutor(max_workers=1) as writer:
            for value in (None,42):
                with self.subTest(value=value):
                    cache=Expiring(k=value)
                    self.assertEqual(read(cache,'k'),(True,value))
                    self.assertEqual(cache,{})

if __name__=='__main__':unittest.main()
