import requests
import allure

from endpoints.endpoint import Endpoint


class GetToken(Endpoint):
    token = None

    @allure.step("Getting a new token")
    def receiving_new_token(self, payload, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.post(f'{self.url}/authorize', json=payload, headers=headers)
        if self.response.status_code == 200:
            self.json = self.response.json()
            self.token = self.json['token']
        return self.response

    @allure.step("Check that token presence in response")
    def check_that_token_presence_in_response(self):
        assert "token" in self.json
        assert self.token is not None
