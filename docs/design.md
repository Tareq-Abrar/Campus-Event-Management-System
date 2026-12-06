# Design decisions
## Incremental process model
Increment 1: event creation/listing and persistence. Increment 2: student records. Increment 3: registration and duplicate validation. Increment 4: notifications. Increment 5: reporting and UI integration. Each increment is tested before integration.
## Design patterns
1. Singleton (creational), Database: one gateway per DB path. Rejected alternative: creating unrelated database managers throughout the application, duplicating configuration.
2. Factory (creational), EventFactory: centralizes event validation and construction. Rejected alternative: repeating validation and direct construction in each route.
3. Observer (behavioral), NotificationManager: notifies subscribers when registration succeeds. Rejected alternative: hard-coding each notification action inside RegistrationService, increasing coupling.
## UML class diagram (PlantUML)
```plantuml
@startuml
class Database
class Event
class EventFactory
class EventService
class UserService
class RegistrationService
class NotificationManager
class ConsoleListener
class ReportService
Database <-- EventService
Database <-- UserService
Database <-- RegistrationService
Database <-- ReportService
EventFactory ..> Event : creates
EventService ..> EventFactory
RegistrationService --> NotificationManager
NotificationManager o--> ConsoleListener : observers
@enduml
```
