import csv
import io
import unittest

from csv_audit import audit


def inspect(text):
    return audit(csv.reader(io.StringIO(text), strict=True))


class CsvAuditTest(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(inspect('a,b\n"x,y",z\n1,2\n'), {
            "columns": 2, "rows": 2, "issues": [], "ragged_rows": 0,
        })

    def test_ragged(self):
        self.assertEqual(inspect("a,b\n1\n3,4,5\n")["ragged_rows"], 2)

    def test_blank_and_duplicate(self):
        self.assertEqual(inspect("a,A, \n1,2,3\n")["issues"],
                         ["blank_header", "duplicate_header"])

    def test_empty(self):
        self.assertEqual(inspect("")["issues"], ["empty_file"])


if __name__ == "__main__":
    unittest.main()
