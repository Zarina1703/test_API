import pytest
from tests.data.authorize_payload import NEGATIVE_DATA, POSITIVE_DATA
from tests.data.check_token_payload import NEGATIVE_TOKENS


@pytest.mark.parametrize('data', POSITIVE_DATA)
def test_getting_new_token_with_positive_data(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    receive_new_token_endpoint.check_that_status_code_is_200()


@pytest.mark.parametrize('data', NEGATIVE_DATA)
def test_getting_new_token_with_negative_data(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    receive_new_token_endpoint.check_that_status_code_is_400()


@pytest.mark.parametrize('data', POSITIVE_DATA)
def test_getting_new_token_with_negative_headers(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data, headers={"Content-Type": "text/plain"})
    receive_new_token_endpoint.check_that_status_code_is_400()


def test_check_token_with_valid_value(check_token_is_alive_endpoint, base_token):
    check_token_is_alive_endpoint.check_token_is_alive(base_token)
    check_token_is_alive_endpoint.check_that_status_code_is_200()


@pytest.mark.parametrize('data', NEGATIVE_TOKENS)
def test_check_token_with_invalid_values(check_token_is_alive_endpoint, data):
    check_token_is_alive_endpoint.check_token_is_alive(data)
    check_token_is_alive_endpoint.check_that_status_code_is_404()
    check_token_is_alive_endpoint.check_response_time_less_1000ms()
