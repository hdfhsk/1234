from api.login import LoginAPI
from tools import assert_common


class TestLoginApi :
    def setup_method(self):
        self.login_api=LoginAPI()
        self.response=self.login_api.get_captcha()
        assert_common(self.response)
    #登陆成功
    def test_login_success(self):
        self.response=self.login_api.login(
            login_data={
                "username": "admin",
                "password": "HM_2023_test",
                "code": "2",
                "uuid": self.response.json()["uuid"]
            }
        )
        assert_common(self.response)
        pass
    #用户名为空
    def test_login_username_is_null(self):
        self.response = self.login_api.login(
            login_data={
                "username": "",
                "password": "HM_2023_test",
                "code": "2",
                "uuid": self.response.json()["uuid"]
            }
        )
        assert_common(self.response,200,500,"错误")
    #用户名不存在
    def test_login_username_not_exist(self):
        self.response = self.login_api.login(
            login_data={
                "username": "admin666",
                "password": "HM_2023_test",
                "code": "2",
                "uuid": self.response.json()["uuid"]
            }
        )
        assert_common(self.response,200,500,"错误")