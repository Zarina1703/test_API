import requests
import allure

from endpoints.endpoint import Endpoint


class Authorize(Endpoint):
    token = None

    @allure.step("Getting a new token")
    def receiving_new_token(self, name, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.post(f'{self.url}/authorize', json=name, headers=headers)
        # if self.response.status_code == 200:
        #     self.json = self.response.json()
        #     self.token = self.json['token']
        return self.response
