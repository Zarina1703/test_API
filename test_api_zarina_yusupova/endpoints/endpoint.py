import allure


class Endpoint:
    url = 'http://memesapi.course.qa-practice.com/'
    response = None
    json = None
    headers = {"Content-Type": "application/json"}

    @allure.step('Check that 400 error received')
    def check_that_status_code_is_400(self):
        assert self.response.status_code == 400

    @allure.step('Check that response is 200')
    def check_that_status_code_is_200(self):
        assert self.response.status_code == 200
