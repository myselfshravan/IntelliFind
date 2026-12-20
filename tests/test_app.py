"""Headless smoke tests: every IntelliFind screen renders without touching the network."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
OPTIONS = ["Home", "Lost", "Found", "About Us", "Get"]


def _app(script="Home.py"):
    return AppTest.from_file(str(ROOT / script), default_timeout=30)


@pytest.mark.parametrize("option", OPTIONS)
def test_every_sidebar_option_renders(option):
    at = _app().run()
    at.sidebar.selectbox[0].set_value(option).run()
    assert not at.exception


def test_found_requires_an_upload_before_posting():
    at = _app().run()
    at.sidebar.selectbox[0].set_value("Found").run()
    assert not at.exception
    assert at.button[0].disabled


@pytest.mark.parametrize("category", ["Electronics", "Clothing", "Accessories"])
def test_lost_offers_item_types_per_category(category):
    at = _app().run()
    at.sidebar.selectbox[0].set_value("Lost").run()
    main = [sb for sb in at.selectbox if sb.label.startswith("what category")]
    main[0].set_value(category).run()
    assert not at.exception
    item_type = [sb for sb in at.selectbox if sb.label == f"what type of {category.lower()} is it?"]
    assert len(item_type) == 1


def test_lost_other_asks_for_free_text():
    at = _app().run()
    at.sidebar.selectbox[0].set_value("Lost").run()
    [sb for sb in at.selectbox if sb.label.startswith("what category")][0].set_value("Other").run()
    assert len(at.text_input) == 1


def test_sis_lookup_waits_for_usn_and_dob():
    at = _app("sis.py").run()
    assert not at.exception
    assert at.button[0].disabled
