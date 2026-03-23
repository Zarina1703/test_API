import pytest
from tests.data.authorize_payload import NEGATIVE_DATA_FOR_AUTHORIZE, POSITIVE_DATA_FOR_AUTHORIZE
from tests.data.check_token_payload import NEGATIVE_TOKENS
from tests.data.authorize_headers_payload import NEGATIVE_AUTHORIZE_HEADERS
from tests.data.create_meme_payload import POSITIVE_DATA_FOR_POST_MEME, NEGATIVE_DATA_FOR_POST_MEME
from tests.data.update_meme_payload import (POSITIVE_DATA_FOR_PUT_MEME, NEGATIVE_DATA_FOR_PUT_MEME)
from tests.data.common_negative_meme_id import NEGATIVE_MEME_ID


@pytest.mark.parametrize('data', POSITIVE_DATA_FOR_AUTHORIZE)
def test_getting_new_token_with_positive_data(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    receive_new_token_endpoint.check_that_status_code_is_200()
    receive_new_token_endpoint.check_that_token_presence_in_response()
    receive_new_token_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_DATA_FOR_AUTHORIZE)
def test_getting_new_token_with_negative_data(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data)
    receive_new_token_endpoint.check_that_status_code_is_400()
    receive_new_token_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', POSITIVE_DATA_FOR_AUTHORIZE)
def test_getting_new_token_with_negative_headers(receive_new_token_endpoint, data):
    receive_new_token_endpoint.receiving_new_token(data, headers={"Content-Type": "text/plain"})
    receive_new_token_endpoint.check_that_status_code_is_400()


def test_check_token_with_valid_value(check_token_is_alive_endpoint, base_token):
    check_token_is_alive_endpoint.check_token_is_alive(base_token)
    check_token_is_alive_endpoint.check_that_status_code_is_200()
    check_token_is_alive_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_TOKENS)
def test_check_token_with_invalid_values(check_token_is_alive_endpoint, data):
    check_token_is_alive_endpoint.check_token_is_alive(data)
    check_token_is_alive_endpoint.check_that_status_code_is_404()
    check_token_is_alive_endpoint.check_response_time_less_1000ms()


def test_receive_list_of_memes_with_valid_headers(get_list_of_memes_endpoint):
    get_list_of_memes_endpoint.get_all_memes()
    get_list_of_memes_endpoint.check_that_status_code_is_200()
    get_list_of_memes_endpoint.check_content_type_is_json()
    get_list_of_memes_endpoint.check_required_fields_in_response_and_their_types_when_get_list_of_memes()
    get_list_of_memes_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
def test_receive_list_of_memes_by_unauthorized_user(get_list_of_memes_endpoint, data):
    get_list_of_memes_endpoint.get_all_memes(data)
    get_list_of_memes_endpoint.check_that_status_code_is_401()
    get_list_of_memes_endpoint.check_response_time_less_1000ms()


def test_receive_meme_by_valid_meme_id(get_one_meme_endpoint, meme_id_for_tests):
    get_one_meme_endpoint.get_one_meme(meme_id_for_tests)
    get_one_meme_endpoint.check_that_object_id_is_correct(meme_id_for_tests)
    get_one_meme_endpoint.check_that_status_code_is_200()
    get_one_meme_endpoint.check_content_type_is_json()
    get_one_meme_endpoint.check_required_fields_and_their_types_in_response_when_get_or_post_one_meme()
    get_one_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_MEME_ID)
def test_receive_meme_by_invalid_meme_id(get_one_meme_endpoint, data):
    get_one_meme_endpoint.get_one_meme(data)
    get_one_meme_endpoint.check_that_status_code_is_404()
    get_one_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
def test_receive_meme_by_id_by_unauthorized_user(get_one_meme_endpoint, meme_id_for_tests, data):
    get_one_meme_endpoint.get_one_meme(meme_id_for_tests, headers=data)
    get_one_meme_endpoint.check_that_status_code_is_401()
    get_one_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', POSITIVE_DATA_FOR_POST_MEME)
def test_post_meme_with_positive_data(create_meme_endpoint, data):
    create_meme_endpoint.create_new_meme(data)
    create_meme_endpoint.check_that_status_code_is_200()
    create_meme_endpoint.check_content_type_is_json()
    create_meme_endpoint.check_required_fields_and_their_types_in_response_when_get_or_post_one_meme()
    create_meme_endpoint.check_that_values_of_fields_are_correct(data)
    create_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_DATA_FOR_POST_MEME)
def test_post_meme_with_negative_data(create_meme_endpoint, data):
    create_meme_endpoint.create_new_meme(data)
    create_meme_endpoint.check_that_status_code_is_400()
    create_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
def test_post_meme_by_unauthorized_user(create_meme_endpoint, data):
    create_meme_endpoint.create_new_meme(payload=POSITIVE_DATA_FOR_POST_MEME[0], headers=data)
    create_meme_endpoint.check_that_status_code_is_401()


@pytest.mark.parametrize('data', POSITIVE_DATA_FOR_PUT_MEME)
def test_put_meme_with_positive_data(update_meme_endpoint, meme_id_for_tests, data, prepared_payload_for_put_meme):
    payload = prepared_payload_for_put_meme(data)
    update_meme_endpoint.make_changes_in_meme(meme_id_for_tests, payload)
    update_meme_endpoint.check_that_status_code_is_200()
    update_meme_endpoint.check_content_type_is_json()
    update_meme_endpoint.check_that_values_of_fields_are_correct(payload)
    update_meme_endpoint.check_response_time_less_1000ms()
    update_meme_endpoint.check_required_fields_and_their_types_in_response_when_get_or_post_one_meme()


@pytest.mark.parametrize('data', NEGATIVE_DATA_FOR_PUT_MEME)
def test_put_meme_with_negative_data(update_meme_endpoint, meme_id_for_tests, data, prepared_payload_for_put_meme):
    payload = prepared_payload_for_put_meme(data)
    update_meme_endpoint.make_changes_in_meme(meme_id_for_tests, payload)
    update_meme_endpoint.check_that_status_code_is_400()
    update_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_MEME_ID)
def test_put_meme_by_invalid_id(update_meme_endpoint, data):
    payload = POSITIVE_DATA_FOR_PUT_MEME[0]
    update_meme_endpoint.make_changes_in_meme(data, payload)
    update_meme_endpoint.check_that_status_code_is_404()
    update_meme_endpoint.check_response_time_less_1000ms()


def test_put_meme_created_by_another_user(update_meme_endpoint, meme_id_created_second_user):
    payload = POSITIVE_DATA_FOR_PUT_MEME[0]
    update_meme_endpoint.make_changes_in_meme(meme_id_created_second_user, payload)
    update_meme_endpoint.check_that_status_code_is_403()
    update_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', POSITIVE_DATA_FOR_PUT_MEME)
def test_put_meme_by_unauthorized_user(update_meme_endpoint, data, meme_id_for_tests, prepared_payload_for_put_meme):
    payload = prepared_payload_for_put_meme(data)
    update_meme_endpoint.make_changes_in_meme(meme_id_for_tests, payload, headers={'Authorization': '111'})
    update_meme_endpoint.check_that_status_code_is_401()
    update_meme_endpoint.check_response_time_less_1000ms()


def test_delete_meme_with_valid_id(delete_one_meme_endpoint, meme_id_for_tests, get_one_meme_endpoint):
    delete_one_meme_endpoint.delete_one_meme(meme_id_for_tests)
    delete_one_meme_endpoint.check_that_status_code_is_200()
    get_one_meme_endpoint.get_one_meme(meme_id_for_tests)
    get_one_meme_endpoint.check_that_status_code_is_404()
    delete_one_meme_endpoint.check_response_time_less_1000ms()


def test_delete_meme_with_invalid_id_in_string_format(delete_one_meme_endpoint, meme_id_for_tests):
    delete_one_meme_endpoint.delete_one_meme(str(meme_id_for_tests))
    delete_one_meme_endpoint.check_that_status_code_is_400()
    delete_one_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_MEME_ID)
def test_delete_meme_with_invalid_id(delete_one_meme_endpoint, data):
    delete_one_meme_endpoint.delete_one_meme(data)
    delete_one_meme_endpoint.check_that_status_code_is_404()
    delete_one_meme_endpoint.check_response_time_less_1000ms()


def test_delete_meme_created_by_another_user(delete_one_meme_endpoint, meme_id_created_second_user):
    delete_one_meme_endpoint.delete_one_meme(meme_id_created_second_user)
    delete_one_meme_endpoint.check_that_status_code_is_403()
    delete_one_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
def test_delete_meme_by_unauthorized_user(delete_one_meme_endpoint, meme_id_for_tests, data):
    delete_one_meme_endpoint.delete_one_meme(meme_id_for_tests, headers=data)
    delete_one_meme_endpoint.check_that_status_code_is_401()
    delete_one_meme_endpoint.check_response_time_less_1000ms()
