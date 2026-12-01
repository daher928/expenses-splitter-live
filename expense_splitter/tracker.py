"""Core split logic for the expense splitter.

All money is integer cents in the trip currency. No floats in this module.
"""

from dataclasses import dataclass, field


@dataclass
class Expense:
    payer: str
    amount_cents: int
    description: str
    participants: list[str]


@dataclass
class ExpenseTracker:
    """Stateful tracker: the single source of truth for a trip."""

    _members: list[str] = field(default_factory=list)
    _expenses: list[Expense] = field(default_factory=list)

    @property
    def members(self) -> list[str]:
        return list(self._members)

    def add_member(self, name: str) -> None:
        name = name.strip()
        if not name:
            raise ValueError("Member name must not be empty")
        if name in self._members:
            raise ValueError(f"Member already exists: {name}")
        self._members.append(name)

    def remove_member(self, name: str) -> None:
        if name not in self._members:
            raise ValueError(f"Unknown member: {name}")
        for expense in self._expenses:
            if expense.payer == name or name in expense.participants:
                raise ValueError(
                    f"Cannot remove {name}: member is part of an expense"
                )
        self._members.remove(name)
