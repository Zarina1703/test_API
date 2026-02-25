import pytest
from tests.data.authorize_payload import NEGATIVE_DATA, POSITIVE_DATA


@pytest.mark.parametrize('data', POSITIVE_DATA)
def test_getting_new_token_with_positive_data(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    print(receive_new_token_endpoint.token)
    receive_new_token_endpoint.check_that_status_code_is_200()


@pytest.mark.parametrize('data', NEGATIVE_DATA)
def test_getting_new_token_with_negative_data(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    print(receive_new_token_endpoint.token)
    receive_new_token_endpoint.check_that_status_code_is_400()


@pytest.mark.parametrize('data', POSITIVE_DATA)
def test_getting_new_token_with_negative_headers(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data, headers={"Content-Type": "text/plain"})
    receive_new_token_endpoint.check_that_status_code_is_400()


def test_check_token(check_token_is_alive_endpoint, base_token):
    check_token_is_alive_endpoint.check_token_is_alive(base_token)
    check_token_is_alive_endpoint.check_that_status_code_is_200()





