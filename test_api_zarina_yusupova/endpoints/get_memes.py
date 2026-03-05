import requests
import allure

from endpoints.endpoint import Endpoint


class GetMemes(Endpoint):
    @allure.step('Run get all memes')
    def get_all_memes(self, headers=None):
        headers = headers if headers is not None else self.headers
        self.response = requests.get(f'{self.url}/meme', headers=headers)
        return self.response
