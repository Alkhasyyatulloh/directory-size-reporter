import os, tempfile, unittest
from directory_size_reporter import scan, human
class T(unittest.TestCase):
    def test_scan(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "a.txt"), "wb").write(b"x" * 100)
            open(os.path.join(d, "b.bin"), "wb").write(b"y" * 50)
            r = scan(d)
            self.assertEqual(r["total"], 150); self.assertEqual(r["by_ext"][".txt"], 100)
    def test_human(self): self.assertEqual(human(2048), "2.0 KB")
if __name__ == "__main__": unittest.main()
