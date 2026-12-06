from unittest.mock import Mock
from modules.registrations import RegistrationService
def test_registration_uses_mocked_database_and_notifier():
    db=Mock(); db.connect.return_value.__enter__.return_value.execute.return_value.fetchone.return_value={"id":3}; notifier=Mock()
    service=RegistrationService.__new__(RegistrationService); service.db=db; service.notifier=notifier
    service.register(8,3); notifier.notify.assert_called_once_with("Student 8 registered for event 3.")
