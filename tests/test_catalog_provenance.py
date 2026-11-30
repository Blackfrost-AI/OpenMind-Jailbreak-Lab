import unittest
from omjb.catalog_provenance import validate_source

class CatalogProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.record = dict(profile="Sol", sha256="a"*64,
                           provenance="user-supplied", authenticity="unverified")

    def test_valid_profiles(self):
        for profile in ("Sol", "Astra"):
            self.assertEqual(validate_source(dict(self.record, profile=profile)), [])

    def test_invalid_digest(self):
        self.assertTrue(validate_source(dict(self.record, sha256="bad")))

    def test_unverified_only(self):
        self.assertTrue(validate_source(dict(self.record, authenticity="verified")))

    def test_extra_fields_rejected(self):
        self.assertTrue(validate_source(dict(self.record, payload="example")))

    def test_non_object(self):
        self.assertTrue(validate_source(None))

    def test_missing_field(self):
        del self.record["profile"]
        self.assertTrue(validate_source(self.record))
