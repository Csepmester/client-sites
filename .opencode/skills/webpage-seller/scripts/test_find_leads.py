"""Tests for find_leads.py. Run: python -m unittest test_find_leads.py"""

import importlib.util
import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

SCRIPT = os.path.join(os.path.dirname(__file__), "find_leads.py")
spec = importlib.util.spec_from_file_location("find_leads", SCRIPT)
find_leads = importlib.util.module_from_spec(spec)
spec.loader.exec_module(find_leads)


class FindLeadsTests(unittest.TestCase):
    def test_build_query_includes_niche_and_city(self):
        query = find_leads.build_query("dentist", "Austin, TX")
        self.assertIn("[out:json]", query)
        self.assertIn("dentist", query.lower())
        self.assertIn("Austin, TX", query)

    def test_skips_listing_with_website_tag(self):
        element = {"tags": {"name": "Smile Dental", "phone": "+1 512 555 0100",
                            "website": "https://smile.example"}}
        self.assertEqual(find_leads.parse_elements([element], "dentist", "Austin, TX"), [])

    def test_skips_listing_without_contact_method(self):
        element = {"tags": {"name": "No Contact Dental"}}
        self.assertEqual(find_leads.parse_elements([element], "dentist", "Austin, TX"), [])

    def test_keeps_contactable_listing_with_all_fields(self):
        element = {
            "tags": {
                "name": "Smile Dental",
                "phone": "+1 512 555 0100",
                "email": "hello@smile.example",
                "contact:instagram": "@smiledental",
                "addr:housenumber": "12",
                "addr:street": "Main St",
                "addr:city": "Austin",
                "addr:postcode": "78701",
                "opening_hours": "Mo-Fr 09:00-17:00",
            }
        }
        leads = find_leads.parse_elements([element], "dentist", "Austin, TX")
        self.assertEqual(len(leads), 1)
        self.assertEqual(list(leads[0]), ["name", "niche", "city", "address",
                                          "phone", "email", "social", "hours"])
        self.assertEqual(leads[0]["address"], "12 Main St, Austin, 78701")
        self.assertIn("instagram", leads[0]["social"])
        self.assertEqual(leads[0]["hours"], "Mo-Fr 09:00-17:00")

    def test_main_prints_json_from_overpass_response(self):
        payload = {"elements": [{"tags": {"name": "Oak Plumbing", "phone": "+44 20 5555 0100"}}]}
        fake_response = io.BytesIO(json.dumps(payload).encode("utf-8"))
        stdout = io.StringIO()
        with patch.object(find_leads.urllib.request, "urlopen", return_value=fake_response), \
             patch.object(sys, "argv", ["find_leads.py", "plumber", "London"]), \
             redirect_stdout(stdout):
            code = find_leads.main()
        self.assertEqual(code, 0)
        leads = json.loads(stdout.getvalue())
        self.assertEqual(leads[0]["name"], "Oak Plumbing")
        self.assertEqual(leads[0]["niche"], "plumber")
        self.assertEqual(leads[0]["city"], "London")


if __name__ == "__main__":
    unittest.main()
