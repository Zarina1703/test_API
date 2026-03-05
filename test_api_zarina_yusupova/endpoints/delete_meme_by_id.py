import requests
import allure

from endpoints.endpoint import Endpoint


class DeleteMeme(Endpoint):
    @allure.step("Run delete meme by id")
    def delete_one_meme(self, meme_id, headers=None):
        headers = headers if headers is not None else self.headers
        self.response = requests.delete(f'{self.url}/meme/{meme_id}', headers=headers)
        return self.response
