from api.login import LoginAPI
from tools import *
import pytest
from config import *

class TestLoginApi :
    def setup_method(self):
        self.login_api=LoginAPI()
        self.response=self.login_api.get_captcha()
        assert_common(self.response)
    #登陆成功
    @pytest.mark.parametrize("username,password,code,status,code2,msg",read_json(f"{project_path}/data/login.json"))
    def test_login_success(self,username,password,code,status,code2,msg):
        self.response=self.login_api.login(
            login_data={
                "username": username,
                "password": password,
                "code": code,
                "uuid": self.response.json()["uuid"]
            }
        )
        assert_common(self.response,status,code2,msg)