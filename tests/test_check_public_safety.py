import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check-public-safety.py"
spec = importlib.util.spec_from_file_location("public_safety", SCRIPT)
scanner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scanner)

PRIVATE = ".".join(("10", "0", "0", "7"))
TAILNET = ".".join(("100", "64", "0", "7"))
PUBLIC = ".".join(("93", "184", "216", "34"))
MAC = ":".join(("02", "00", "00", "00", "00", "07"))
ALIAS = "pv" + "e42"


class PatternTests(unittest.TestCase):
    def test_classify(self):
        for value, expected in [
            ("192.0.2.7", None),
            (PRIVATE, "RFC 1918 address (use a documentation address)"),
            (TAILNET, "tailnet address (identifies a device)"),
            ("1.1.1.1", None),
            (PUBLIC, "public IPv4 address"),
        ]:
            with self.subTest(value=value):
                self.assertEqual(scanner.classify(value), expected)

    def test_mac(self):
        self.assertIsNotNone(scanner.MAC.fullmatch(MAC))
        self.assertIsNone(scanner.MAC.search("a" + MAC))

    def test_alias(self):
        self.assertIsNotNone(scanner.INTERNAL_HOST.fullmatch(ALIAS))
        self.assertIsNone(scanner.INTERNAL_HOST.search("example" + ALIAS))
