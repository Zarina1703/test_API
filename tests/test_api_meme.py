import pytest

NEGATIVE_DATA = [
    {'name': 55},
    {'name': True},
    {'name': 3.14},
    {'name': {'name': ''}},
    {'name': ['Zarina']},
    {}
]


@pytest.mark.parametrize('data', NEGATIVE_DATA)
def test_getting_new_token(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    receive_new_token_endpoint.check_bad_request()


def test_getting_new_token2(receive_new_token_endpoint):
    receive_new_token_endpoint.receiving_new_token({'name': 'Zarina'})
    print(receive_new_token_endpoint.response.status_code)
