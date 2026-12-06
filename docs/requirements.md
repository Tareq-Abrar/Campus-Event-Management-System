# Requirements and use cases
## Functional requirements
FR1 Organizer can create an event with title and date.
FR2 Visitors can view available events.
FR3 Students can register for an existing event.
FR4 The system rejects blank names, missing events and duplicate registrations.
FR5 Dashboard displays event, student and registration counts.
FR6 Successful registration triggers notification observers.
FR7 Data persists in SQLite across restarts.
## Non-functional requirements
NFR1 Usability: simple browser forms and clear feedback.
NFR2 Reliability: validate required data and prevent duplicate registration.
NFR3 Maintainability: separate responsibilities into modules.
NFR4 Extensibility: services and notification observers can be extended independently.
NFR5 Portability: Python-based application runs on common desktop operating systems.
## User stories
- As an organizer, I want to create an event so students can discover it.
- As a student, I want to register so my participation is recorded.
- As an administrator, I want summary counts to monitor participation.
## Use cases
Organizer: dashboard -> enter title/date -> submit -> event appears. Student: dashboard -> choose event -> enter name -> register -> confirmation appears. Admin: dashboard -> inspect summary counts.
