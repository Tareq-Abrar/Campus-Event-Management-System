# Testing strategy
- Unit tests: Factory valid/invalid input and Observer notification.
- Integration tests: Flask test client exercises event creation and registration with temporary SQLite storage.
- Mock: unittest.mock.Mock isolates database/notifier collaborators in a focused service test.
- Selenium: optional browser-level test checks page title and event form in Chrome.
- Coverage: run `coverage run -m pytest -m "not selenium"` then `coverage report -m`; record the actual percentage produced on your computer.
## TDD cycle to document
Red: write a test for expected behavior and observe failure. Green: implement the minimum code to pass. Refactor: improve structure while keeping tests green. The supplied code is a starter; use your own commits and test runs as evidence rather than claiming historical test-first work that did not happen.
