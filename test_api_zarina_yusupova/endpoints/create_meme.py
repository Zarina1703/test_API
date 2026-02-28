import requests
import allure

from endpoints.endpoint import Endpoint


class CreateMeme(Endpoint):
    meme_id = None

    @allure.step("Run create new meme")
    def create_new_meme(self, payload, headers=None):
        headers = headers if headers is not None else self.headers
        self.response = requests.post(f'{self.url}/meme', json=payload, headers=headers)
        self.json = self.response.json()
        self.meme_id = self.json['id']
        return self.response

