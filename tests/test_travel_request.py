from datetime import date
from urllib.parse import urlsplit
import unittest
from travel_request import build_search_link

class TravelRequestTests(unittest.TestCase):
    def link(self, location="New Delhi, India", check_in="2030-02-01", check_out="2030-02-03", adults=2):
        return build_search_link(location, check_in, check_out, adults, today=date(2030, 1, 1))

    def test_link_format(self):
        self.assertEqual(self.link(), "https://www.kayak.co.in/hotels/New%20Delhi%2C%20India/2030-02-01/2030-02-03/2adults")

    def test_path_and_query_are_encoded(self):
        url = urlsplit(self.link("A/B?foo=#fragment"))
        self.assertEqual(url.hostname, "www.kayak.co.in")
        self.assertEqual(url.query, "")
        self.assertEqual(url.fragment, "")
        self.assertIn("A%2FB%3Ffoo%3D%23fragment", url.path)

    def test_unicode(self):
        self.assertIn("%E6%9D%B1%E4%BA%AC", self.link("東京"))

    def test_invalid_locations(self):
        for value in ("", "   ", ".", "..", "a\nb", "x"*151):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.link(value)

    def test_invalid_dates(self):
        for start, end in (("20300201", "2030-02-03"), ("2030-02-30", "2030-03-01"),
                           ("2029-12-31", "2030-02-01"), ("2030-02-03", "2030-02-03"),
                           ("2030-02-04", "2030-02-03")):
            with self.subTest(start=start, end=end), self.assertRaises(ValueError):
                self.link(check_in=start, check_out=end)

    def test_invalid_adults(self):
        for value in (0, 11, True, 1.5):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.link(adults=value)

if __name__ == "__main__":
    unittest.main()
