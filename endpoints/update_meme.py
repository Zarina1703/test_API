import requests
import allure

from endpoints.endpoint import Endpoint


class UpdateMeme(Endpoint):
    @allure.step('Run update a meme')
    def make_changes_in_meme(self, meme_id, payload, headers=None):
        headers = headers if headers is not None else self.headers
        self.response = requests.put(f'{self.url}/meme/{meme_id}', json=payload, headers=headers)
        return self.response
