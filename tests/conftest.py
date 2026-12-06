import pytest
from app import create_app
from modules.database import Database
@pytest.fixture
def app(tmp_path):
    path=str(tmp_path/"test.db"); Database._instances.pop(path,None)
    a=create_app(Database(path)); a.config.update(TESTING=True); yield a; Database._instances.pop(path,None)
@pytest.fixture
def client(app): return app.test_client()
