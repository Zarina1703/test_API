import pytest
from endpoints.authorization import Authorize


@pytest.fixture()
def receive_new_token_endpoint():
    return Authorize()
