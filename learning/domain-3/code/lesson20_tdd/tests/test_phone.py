# tests/test_phone.py: write this FIRST (step 1 of test-driven iteration)
from phone import normalise


def test_spaces():        assert normalise("98765 43210") == "+91 98765 43210"
def test_dashes():        assert normalise("+91-98765-43210") == "+91 98765 43210"
def test_leading_zero():  assert normalise("098765 43210") == "+91 98765 43210"
def test_none():          assert normalise(None) is None   # edge case
def test_empty():         assert normalise("") is None     # edge case: don't guess
