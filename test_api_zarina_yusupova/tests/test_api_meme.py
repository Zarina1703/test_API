import pytest
from tests.data.authorize_payload import NEGATIVE_DATA, POSITIVE_DATA
from tests.data.check_token_payload import NEGATIVE_TOKENS
from tests.data.authorize_headers_payload import NEGATIVE_AUTHORIZE_HEADERS
from tests.data.get_meme_by_id_payload import INVALID_MEME_ID
from tests.data.create_meme_payload import POSITIVE_DATA_FOR_POST_MEME, NEGATIVE_DATA_FOR_POST_MEME


#
# @pytest.mark.parametrize('data', POSITIVE_DATA)
# def test_getting_new_token_with_positive_data(receive_new_token_endpoint, data):
#     receive_new_token_endpoint.receiving_new_token(data)
#     receive_new_token_endpoint.check_that_status_code_is_200()
#     receive_new_token_endpoint.check_response_time_less_1000ms()
#
#
# @pytest.mark.parametrize('data', NEGATIVE_DATA)
# def test_getting_new_token_with_negative_data(receive_new_token_endpoint, data):
#     receive_new_token_endpoint.receiving_new_token(data)
#     receive_new_token_endpoint.check_that_status_code_is_400()
#     receive_new_token_endpoint.check_response_time_less_1000ms()
#
#
# @pytest.mark.parametrize('data', POSITIVE_DATA)
# def test_getting_new_token_with_negative_headers(receive_new_token_endpoint, data):
#     receive_new_token_endpoint.receiving_new_token(data, headers={"Content-Type": "text/plain"})
#     receive_new_token_endpoint.check_that_status_code_is_400()
#
#
# def test_check_token_with_valid_value(check_token_is_alive_endpoint, base_token):
#     check_token_is_alive_endpoint.check_token_is_alive(base_token)
#     check_token_is_alive_endpoint.check_that_status_code_is_200()
#     check_token_is_alive_endpoint.check_response_time_less_1000ms()
#
#
# @pytest.mark.parametrize('data', NEGATIVE_TOKENS)
# def test_check_token_with_invalid_values(check_token_is_alive_endpoint, data):
#     check_token_is_alive_endpoint.check_token_is_alive(data)
#     check_token_is_alive_endpoint.check_that_status_code_is_404()
#     check_token_is_alive_endpoint.check_response_time_less_1000ms()

#
# def test_receive_list_of_memes_with_valid_headers(get_list_of_memes_endpoint):
#     get_list_of_memes_endpoint.get_all_memes()
#     get_list_of_memes_endpoint.check_that_status_code_is_200()
#     get_list_of_memes_endpoint.check_content_type_is_json()
#     get_list_of_memes_endpoint.check_required_fields_in_response_and_their_types_when_get_list_of_memes()
#     get_list_of_memes_endpoint.check_response_time_less_1000ms()
#
#
# @pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
# def test_receive_list_of_memes_with_invalid_headers(get_list_of_memes_endpoint, data):
#     get_list_of_memes_endpoint.get_all_memes(data)
#     get_list_of_memes_endpoint.check_that_status_code_is_401()
#     get_list_of_memes_endpoint.check_response_time_less_1000ms()

#
# def test_receive_object_by_valid_id(get_one_meme_endpoint, meme_id_for_tests):
#     get_one_meme_endpoint.get_one_meme(meme_id_for_tests)
#     get_one_meme_endpoint.check_that_object_id_is_correct(meme_id_for_tests)
#     get_one_meme_endpoint.check_that_status_code_is_200()
#     get_one_meme_endpoint.check_content_type_is_json()
#     get_one_meme_endpoint.check_required_fields_and_their_types_in_response_when_get_or_post_one_meme()
#     get_one_meme_endpoint.check_response_time_less_1000ms()
#
#
# @pytest.mark.parametrize('data', INVALID_MEME_ID)
# def test_receive_object_by_invalid_id(get_one_meme_endpoint, data):
#     get_one_meme_endpoint.get_one_meme(data)
#     get_one_meme_endpoint.check_that_status_code_is_404()
#     get_one_meme_endpoint.check_response_time_less_1000ms()
#
#
# @pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
# def test_receive_object_by_id_with_invalid_headers(get_one_meme_endpoint, meme_id_for_tests, data):
#     get_one_meme_endpoint.get_one_meme(meme_id_for_tests, headers=data)
#     get_one_meme_endpoint.check_that_status_code_is_401()
#     get_one_meme_endpoint.check_response_time_less_1000ms()

#
# @pytest.mark.parametrize('data', POSITIVE_DATA_FOR_POST_MEME)
# def test_post_meme_with_positive_data(create_meme_endpoint, data):
#     create_meme_endpoint.create_new_meme(data)
#     create_meme_endpoint.check_that_status_code_is_200()
#     create_meme_endpoint.check_content_type_is_json()
#     create_meme_endpoint.check_required_fields_and_their_types_in_response_when_get_or_post_one_meme()
#     create_meme_endpoint.check_that_values_of_fields_are_correct(data)
#     create_meme_endpoint.check_response_time_less_1000ms()


# @pytest.mark.parametrize('data', NEGATIVE_DATA_FOR_POST_MEME)
# def test_post_meme_with_negative_data(create_meme_endpoint, data):
#     create_meme_endpoint.create_new_meme(data)
#     create_meme_endpoint.check_that_status_code_is_400()
#     create_meme_endpoint.check_response_time_less_1000ms()


@pytest.mark.parametrize('data', NEGATIVE_AUTHORIZE_HEADERS)
def test_post_meme_with_invalid_headers(create_meme_endpoint, data):
    create_meme_endpoint.create_new_meme(payload=POSITIVE_DATA_FOR_POST_MEME[0], headers=data)
    create_meme_endpoint.check_that_status_code_is_401()
