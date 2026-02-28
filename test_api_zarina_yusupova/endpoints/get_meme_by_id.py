import requests
import allure

from endpoints.endpoint import Endpoint


class GetOneMeme(Endpoint):
    @allure.step("Run get meme by id")
    def get_one_meme(self, meme_id, headers=None):
        headers = headers if headers is not None else self.headers
        self.response = requests.get(f'{self.url}/meme/{meme_id}', headers=headers)
        self.json = self.response.json()
        return self.response

    @allure.step("Check that object id is correct")
    def check_that_object_id_is_correct(self, meme_id):
        assert self.json["id"] == meme_id
