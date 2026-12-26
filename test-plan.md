# Test Plan — Sample Web Shop (practice)
## Scope
Login, product search, cart, checkout. Out of scope: payment provider internals.
## Approach
Manual exploratory testing + automated smoke tests (pytest/Playwright).
Risk-based priority: checkout and login first.
## Entry / exit criteria
Entry: test environment up, test data ready. Exit: no open critical/high bugs,
smoke suite green.
## Environments
Chrome/Firefox latest, mobile viewport 390x844.
