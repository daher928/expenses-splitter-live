import pytest

from expense_splitter import ExpenseTracker


def test_add_member_appears_in_roster():
    tracker = ExpenseTracker()
    tracker.add_member("Anna")
    assert tracker.members == ["Anna"]


def test_members_keep_insertion_order():
    tracker = ExpenseTracker()
    tracker.add_member("Ben")
    tracker.add_member("Anna")
    tracker.add_member("Cleo")
    assert tracker.members == ["Ben", "Anna", "Cleo"]


def test_add_member_strips_whitespace():
    tracker = ExpenseTracker()
    tracker.add_member("  Anna  ")
    assert tracker.members == ["Anna"]


def test_add_member_rejects_empty_name():
    tracker = ExpenseTracker()
    with pytest.raises(ValueError):
        tracker.add_member("   ")


def test_add_member_rejects_duplicate():
    tracker = ExpenseTracker()
    tracker.add_member("Anna")
    with pytest.raises(ValueError):
        tracker.add_member("Anna")


def test_remove_member_without_expenses():
    tracker = ExpenseTracker()
    tracker.add_member("Anna")
    tracker.add_member("Ben")
    tracker.remove_member("Anna")
    assert tracker.members == ["Ben"]


def test_remove_unknown_member_rejected():
    tracker = ExpenseTracker()
    with pytest.raises(ValueError):
        tracker.remove_member("Ghost")
