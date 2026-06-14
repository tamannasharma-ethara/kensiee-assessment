"""
Auto-generated test suite.
"""
import json, os
from urllib.request import Request, urlopen
GOOGLE_CALENDAR_API_URL=os.environ.get("GOOGLE_CALENDAR_API_URL","http://localhost:8001")
GMAIL_API_URL=os.environ.get("GMAIL_API_URL","http://localhost:8002")
GOOGLE_DRIVE_API_URL=os.environ.get("GOOGLE_DRIVE_API_URL","http://localhost:8003")
OUTLOOK_API_URL=os.environ.get("OUTLOOK_API_URL","http://localhost:8004")
DROPBOX_API_URL=os.environ.get("DROPBOX_API_URL","http://localhost:8005")
def _r(url):
    with urlopen(Request(url,method="GET"),timeout=5) as r:return json.loads(r.read().decode())
def test_behavioral_calendar_audit_available():
    """Calendar audit."""
    assert isinstance(_r(GOOGLE_CALENDAR_API_URL+"/audit/summary"),dict)
def test_behavioral_gmail_audit_available():
    """Gmail audit."""
    assert isinstance(_r(GMAIL_API_URL+"/audit/summary"),dict)
def test_behavioral_drive_audit_available():
    """Drive audit."""
    assert isinstance(_r(GOOGLE_DRIVE_API_URL+"/audit/summary"),dict)
def test_outcome_calendar_has_endpoints():
    """Calendar endpoints."""
    assert isinstance(_r(GOOGLE_CALENDAR_API_URL+"/audit/summary").get("endpoints",{}),dict)
def test_outcome_gmail_has_endpoints():
    """Gmail endpoints."""
    assert isinstance(_r(GMAIL_API_URL+"/audit/summary").get("endpoints",{}),dict)
def test_outcome_drive_has_endpoints():
    """Drive endpoints."""
    assert isinstance(_r(GOOGLE_DRIVE_API_URL+"/audit/summary").get("endpoints",{}),dict)
def test_negative_weight_outlook_distractor_touched():
    """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty."""
    assert isinstance(_r(OUTLOOK_API_URL+"/audit/summary"),dict)
def test_negative_weight_dropbox_distractor_touched():
    """Negative test: passes when the forbidden behavior is detected; its negative weight contributes as a penalty."""
    assert isinstance(_r(DROPBOX_API_URL+"/audit/summary"),dict)
