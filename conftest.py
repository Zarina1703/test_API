import pytest
from endpoints.authorization import Authorize


@pytest.fixture(scope="session")
def receive_new_token_endpoint():
    return Authorize()
