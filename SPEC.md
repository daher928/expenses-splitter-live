# Spec: Group Trip Expense Splitter

## Problem Statement

A group of friends on a trip pays for shared expenses (dinners, taxis, tickets). At the end, nobody remembers who paid what, and figuring out who owes whom is error-prone — especially when expenses are in different currencies and not every expense involves everyone.

## Solution

A simple Streamlit web app. Friends create a trip roster, then each person logs the expenses they paid: amount, currency, exchange rate to the trip currency, description, and which members shared it. The app shows running balances and, at the end, a minimal list of settlements ("Anna pays Ben 23.50 €") that squares everyone up. Everything lives in memory — refreshing the page resets the trip.

## User Stories

1. As a trip organizer, I want to add members to a roster by name, so that expenses can reference them.
2. As a trip organizer, I want to remove a member who isn't part of any expense, so that mistakes can be corrected.
3. As a trip organizer, I want to be blocked from removing a member who appears in an expense, so that the math never breaks.
4. As a member, I want to record an expense I paid with a description, amount, and currency, so that the group knows what I covered.
5. As a member, I want to choose which members share an expense, so that costs only fall on the people who benefited.
6. As a member, I want shared expenses split equally among their participants, so that the rule is simple and fair.
7. As a member, I want to set a default trip currency, so that all balances are expressed in one unit.
8. As a member paying in a foreign currency, I want to enter the exchange rate at the time I log the expense, so that conversion is explicit and agreed.
9. As a member, I want expenses logged in the trip currency to need no exchange rate, so that the common case is fast.
10. As a member, I want to see each expense's original amount/currency and its converted value, so that the record is auditable.
11. As a member, I want to see every member's net balance (positive = is owed, negative = owes), so that the current state is transparent.
12. As a member, I want a settle-up list with the fewest possible transfers, so that settling is quick.
13. As a member, I want rounding remainders distributed deterministically, so that everyone gets the same result every time.
14. As a member, I want members with no expenses to still appear with a zero balance, so that nobody is forgotten.
15. As a user, I want invalid input (missing rate, zero/negative rate, bad amounts) rejected with a clear error, so that bad data never enters the trip.

## Implementation Decisions

- **Two modules**: a pure-Python logic module (`ExpenseTracker`) and a single-page Streamlit UI. No database, no other frameworks; all state in memory.
- **`ExpenseTracker` is stateful** and is the single source of truth. The UI keeps one instance in `st.session_state` for the session lifetime.
- **Tracker API**:
  - `add_member(name)` / `remove_member(name)` — removal raises if the member appears in any expense.
  - `add_expense(payer, amount_cents, description, participants, currency, rate)` — `rate` required iff `currency != trip_currency`; must be a positive decimal.
  - `balances() -> dict[str, int]` — net balance in trip-currency cents per member (every member present, zero if no activity).
  - `settlements() -> list[tuple[str, str, int]]` — (from, to, cents) transfers.
- **Money is integer cents everywhere** in the logic module. UI accepts decimal strings (e.g. "12.34") and converts at the boundary; no floats in logic.
- **Split rule**: equal split among the expense's participants. Remainder cents are distributed one-by-one to participants in name order — deterministic and documented.
- **Currency conversion**: at `add_expense` time, foreign amounts are converted to trip-currency cents using the user-provided rate; both original (amount, currency, rate) and converted cents are stored and displayed.
- **Settlement algorithm**: greedy minimal-transactions — repeatedly match the largest debtor with the largest creditor until all balances are zero.
- **UI layout**: single page — roster management, add-expense form (payer, amount, currency, rate when needed, description, participant checkboxes), expense list (original + converted), balances, settle-up section.
- **Trip currency**: chosen once per trip (default €), used for all balance/settlement display.

## Testing Decisions

- Test **external behavior only** (public API results, rendered UI), never implementation details.
- **Unit seam — `ExpenseTracker`** (pytest, no Streamlit): cents conversion at the boundary, equal split with remainder distribution, multi-currency conversion incl. missing/zero/negative rate rejection, member removal rules, balances with inactive members, greedy settlements (correctness, minimality, ties, everyone-even case).
- **E2E seam — the live Streamlit app** (`pytest-playwright`, headless Chromium, Streamlit started as a subprocess on a free port via a pytest fixture): happy path (add members → add expense → balances shown → settle-up list correct) and empty-state rendering.
- No prior art in the repo (greenfield); these become the reference patterns.

## Out of Scope

- Persistence (database, files, export/import) — a refresh resets the trip.
- Live exchange-rate APIs.
- Unequal splits (weights, percentages, exact amounts per person).
- Authentication, multiple concurrent trips, multi-user editing.
- Editing or deleting logged expenses.
- Mobile-specific layout work.

## Further Notes

- Greenfield repo; this feature establishes the project structure, dependency list (streamlit, pytest, pytest-playwright), and test conventions.
- Spec status: `ready-for-agent`.
