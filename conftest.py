import pytest
import copy
import os

from tests.data.authorize_payload import POSITIVE_DATA_FOR_AUTHORIZE
from tests.data.create_meme_payload import POSITIVE_DATA_FOR_POST_MEME
from endpoints.get_token import GetToken
from endpoints.check_token_is_alive import CheckToken
from endpoints.get_memes import GetMemes
from endpoints.get_meme_by_id import GetOneMeme
from endpoints.delete_meme_by_id import DeleteMeme
from endpoints.create_meme import CreateMeme
from endpoints.update_meme import UpdateMeme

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
    auth.receiving_new_token(POSITIVE_DATA_FOR_AUTHORIZE[0])
    new_token = auth.token
    with open(token_file, 'w') as f:
        f.write(new_token)
    return new_token


@pytest.fixture()
def second_token():
    auth = GetToken()
    auth.receiving_new_token(POSITIVE_DATA_FOR_AUTHORIZE[2])
    return auth.token


@pytest.fixture()
def get_list_of_memes_endpoint():
    return GetMemes()


@pytest.fixture()
def get_one_meme_endpoint():
    return GetOneMeme()


@pytest.fixture()
def create_meme_endpoint():
    return CreateMeme()


@pytest.fixture()
def delete_one_meme_endpoint():
    return DeleteMeme()


@pytest.fixture()
def meme_id_for_tests(create_meme_endpoint, delete_one_meme_endpoint):
    payload = POSITIVE_DATA_FOR_POST_MEME[0]
    create_meme_endpoint.create_new_meme(payload)
    yield create_meme_endpoint.response.json()['id']
    delete_one_meme_endpoint.delete_one_meme(create_meme_endpoint.response.json()['id'])


@pytest.fixture()
def meme_id_created_second_user(second_token, create_meme_endpoint, delete_one_meme_endpoint):
    payload = POSITIVE_DATA_FOR_POST_MEME[0]
    headers = {'Authorization': second_token}
    create_meme_endpoint.create_new_meme(payload, headers=headers)
    yield create_meme_endpoint.response.json()['id']
    delete_one_meme_endpoint.delete_one_meme(create_meme_endpoint.response.json()['id'], headers=headers)


@pytest.fixture()
def update_meme_endpoint():
    return UpdateMeme()


@pytest.fixture()
def prepared_payload_for_put_meme(meme_id_for_tests):
    def _prepare(data):
        payload = copy.deepcopy(data)
        if 'id' in payload and payload['id'] is None:
            payload['id'] = meme_id_for_tests
        return payload

    return _prepare
