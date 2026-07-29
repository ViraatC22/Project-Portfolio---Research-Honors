import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parent.parent
APP_FILES = [
    PROJECT_ROOT / "Dashboard.py",
    *sorted((PROJECT_ROOT / "pages").glob("*.py")),
]


class PortfolioSmokeTests(unittest.TestCase):
    def test_expected_portfolio_pages_are_present(self):
        self.assertEqual(8, len(APP_FILES))
        self.assertEqual("Dashboard.py", APP_FILES[0].name)

    def test_every_streamlit_page_renders_without_an_exception(self):
        for app_file in APP_FILES:
            with self.subTest(page=app_file.name):
                app = AppTest.from_file(str(app_file)).run(timeout=30)
                exceptions = [exception.value for exception in app.exception]
                self.assertEqual([], exceptions)

    def test_removed_container_width_api_is_not_used(self):
        for app_file in APP_FILES:
            with self.subTest(page=app_file.name):
                self.assertNotIn(
                    "use_container_width=",
                    app_file.read_text(encoding="utf-8"),
                )


if __name__ == "__main__":
    unittest.main()
