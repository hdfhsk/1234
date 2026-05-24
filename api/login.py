from config import *
import requests
#封装登录模块
class LoginAPI:
    #获取验证码
    def get_captcha(self):
        return requests.get(f"{base_url}/api/captchaImage")
    #登录接口
    def login(self,login_data):
        return requests.post(f"{base_url}/api/login", json=login_data)