import pytest

from tests.data.authorize_payload import POSITIVE_DATA
from endpoints.get_token import GetToken
from endpoints.check_token_is_alive import CheckToken
from endpoints.get_memes import GetMemes
import os

token_file = '.token_storage'


@pytest.fixture()
def receive_new_token_endpoint():
    return GetToken()


@pytest.fixture()
def check_token_is_alive_endpoint():
    return CheckToken()


@pytest.fixture(scope='session')
def base_token():
    auth = GetToken()
    check_token = CheckToken()
    cached_token = None
    if os.path.exists(token_file):
        with open(token_file, 'r') as f:
            cached_token = f.read().strip()
    if cached_token:
        check_token.check_token_is_alive(cached_token)
        if check_token.response.status_code == 200:
            return cached_token
    auth.receiving_new_token(POSITIVE_DATA[0])
    new_token = auth.token
    with open(token_file, 'w') as f:
        f.write(new_token)
    return new_token


@pytest.fixture()
def get_list_of_memes_endpoint():
    return GetMemes()
