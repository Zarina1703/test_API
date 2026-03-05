import allure

token_file = '.token_storage'
with open(token_file, 'r') as f:
    token = f.read().strip()


class Endpoint:
    url = 'http://memesapi.course.qa-practice.com/'
    response = None
    json = None
    headers = {"Content-Type": "application/json", "Authorization": f"{token}"}

    @allure.step('Check that 400 error received')
    def check_that_status_code_is_400(self):
        assert self.response.status_code == 400

    @allure.step('Check that response is 200')
    def check_that_status_code_is_200(self):
        assert self.response.status_code == 200

    @allure.step('Check that 404 error received')
    def check_that_status_code_is_404(self):
        assert self.response.status_code == 404

    @allure.step('Check that 403 error received')
    def check_that_status_code_is_403(self):
        assert self.response.status_code == 403

    @allure.step('Check that 401 error received')
    def check_that_status_code_is_401(self):
        assert self.response.status_code == 401

    @allure.step('Check that response time less 1000ms')
    def check_response_time_less_1000ms(self):
        assert self.response.elapsed.total_seconds() < 1

    @allure.step('Check that content type is json')
    def check_content_type_is_json(self):
        assert 'application/json' in self.response.headers.get('Content-Type')

    @allure.step('Check_required_fields_in_response_and_their_types_when_get_list_of_memes')
    def check_required_fields_in_response_and_their_types_when_get_list_of_memes(self):
        if len(self.response.json()) > 0:
            assert "data" in self.response.json()
            required_fields = ["id", "text", "url", "info", "tags"]
            data = self.response.json()["data"]
            for item in data:
                for key in required_fields:
                    assert key in item
                assert isinstance(item["text"], str)
                assert isinstance(item["tags"], list)
                assert isinstance(item["url"], str)
                assert isinstance(item["info"], dict)
                assert isinstance(item["id"], int)

    @allure.step('Check_required_fields_and_their_types_in_response_when_get/post_one_meme')
    def check_required_fields_and_their_types_in_response_when_get_or_post_one_meme(self):
        if len(self.response.json()) > 0:
            required_fields = ["id", "info", "text", "tags", "url", "updated_by"]
            data = self.response.json()
            for field in required_fields:
                assert field in data
            assert isinstance(data["text"], str)
            assert isinstance(data["tags"], list)
            assert isinstance(data["url"], str)
            assert isinstance(data["info"], dict)
            assert isinstance(data["updated_by"], str)
            assert isinstance(data["id"], int)

    @allure.step('Check that values of fields are correct')
    def check_that_values_of_fields_are_correct(self, data):
        assert self.response.json()['text'] == data['text']
        assert self.response.json()['url'] == data['url']
        assert self.response.json()['info'] == data['info']
        assert self.response.json()['tags'] == data['tags']
