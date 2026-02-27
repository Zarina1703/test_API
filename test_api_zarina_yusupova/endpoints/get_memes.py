import requests
import allure

from endpoints.endpoint import Endpoint


class GetMemes(Endpoint):
    @allure.step('Run get all memes')
    def get_all_memes(self, headers=None):
        headers = headers if headers is not None else self.headers
        self.response = requests.get(f'{self.url}/meme', headers=headers)
        return self.response

    def check_required_fields_in_response(self):
        if len(self.response.json()) > 0:
            assert "data" in self.response.json()
            required_fields = ["id", "text", "url", "info", "tags"]
            for key in required_fields:
                assert key in self.response.json()["data"][0]
