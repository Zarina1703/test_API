import requests
import allure

from endpoints.endpoint import Endpoint


class CheckToken(Endpoint):
    def check_token_is_alive(self, token):
        self.response = requests.get(f'{self.url}/authorize/{token}')
