"""Independent audit-tool checks; fixtures are synthetic, not published data."""
import hashlib
import json
import sqlite3
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_expression_coverage import audit, browser_sequence


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


class ExpressionAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.en, self.de, self.ja = [root / name for name in ("en.zip", "de.zip", "ja.sqlite")]
        rows = [
            ["花便り", "はなだより", "exp", "", 0, ["original test"], 2000001, ""],
            ["ハナダヨリ", "ハナダヨリ", "n", "", 0, ["original test"], 2000001, ""],
        ]
        for path in (self.en, self.de):
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("index.json", json.dumps({"revision": "fixture"}))
                z.writestr("term_bank_1.json", json.dumps(rows, ensure_ascii=False))
        with sqlite3.connect(self.ja) as db:
            db.executescript("CREATE TABLE about(key TEXT,value TEXT); CREATE TABLE senses(id TEXT,entry_id TEXT,payload TEXT);")
            db.executemany("INSERT INTO about VALUES (?,?)", [
                ("schema", "2"), ("language", "ja"), ("revision", "fixture"), ("core_sha256", "a" * 64)])
            db.executemany("INSERT INTO senses VALUES (?,?,?)", [
                ("s1", "jmdict:ja:2000001", "{}"), ("s2", "jmdict:ja:2000001", "{}"),
                ("s3", "jmdict:ja:2000002", "{}")])
        self.fixture = {
            "revision": "fixture",
            "artifacts": {"en": digest(self.en), "de": digest(self.de), "jaExpanded": digest(self.ja), "coreExpanded": "a" * 64},
            "expressions": [{"query": "花便り", "variants": ["ハナダヨリ", "はなだより", "花便りが来た"]}]
        }

    def test_form_reading_and_matching_native_entry(self):
        result = audit(self.fixture, self.en, self.de, self.ja)
        self.assertEqual(result["normalizedQueryCount"], 3)
        forms = result["browser"]["en"]["queries"]
        self.assertEqual(forms["花便り"], {"form": 1, "reading": 0, "sequences": [2000001]})
        self.assertEqual(forms["はなだより"], {"form": 1, "reading": 2, "sequences": [2000001]})
        self.assertEqual(forms["花便りが来た"], {"form": 0, "reading": 0, "sequences": []})
        self.assertEqual(result["nativeJapanese"]["entries"], {"2000001": {"entryId": "jmdict:ja:2000001", "senseCount": 2}})
        self.assertNotIn("original test", json.dumps(result))

    def test_checksum_failure(self):
        with self.en.open("ab") as f:
            f.write(b"tamper")
        with self.assertRaisesRegex(ValueError, "checksum"):
            audit(self.fixture, self.en, self.de, self.ja)

    def test_reject_mismatched_pack(self):
        self.fixture["artifacts"]["coreExpanded"] = "b" * 64
        with self.assertRaisesRegex(ValueError, "binding"):
            audit(self.fixture, self.en, self.de, self.ja)

    def test_browser_sequence(self):
        self.assertEqual(browser_sequence("jmdict:ja:2000001"), 2000001)
        # Known release exporter mapping, not a guess based on Japanese spelling.
        self.assertEqual(browser_sequence("omw:ja:0470a5373f8887542798648bed2adb6bb3b4a231e274e92183e9566830b3eb51"),
                         4128010452495394)


if __name__ == "__main__":
    unittest.main()
