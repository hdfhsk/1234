"""
1. 登陆成功
2. 新增课程成功
3. 查询课程成功
4. 上传合同成功
5. 新增合同成功
6. 查询合同列表成功
"""
from random import randint

from api.contract import ContractAPI
from config import project_path
from tools import *
from api.login import LoginAPI
from api.course import CourseAPI
class TestContractAPI:
    #课程id
    course_id=None
    #文件名
    fileName=None
    def setup_method(self):
        #实例化
        self.login_api=LoginAPI()
        self.Course_api=CourseAPI()
        self.contract_api=ContractAPI()
        #获取验证码
        self.response = self.login_api.get_captcha()
        self.Course_api = CourseAPI()
        assert_common(self.response)
        #登录
        login_data = {
            "username": "admin",
            "password": "HM_2023_test",
            "code": "2",
            "uuid": self.response.json()["uuid"]
        }
        self.response=self.login_api.login(login_data)

        assert_common(self.response)

    def test01_add_course(self):
        add_course_data={
             "name": "jack1014-001-测试开发提升课01",
            "subject": "6",
            "price": 899,
            "application": "2",
            "info": "测试开发提升课01"}
        self.response=self.Course_api.add_course_data(add_course_data=add_course_data,
                                                 token=self.response.json().get("token"))
        print(self.response.json())
        assert_common(self.response)

    def test02_query_course(self):
        query_data={
            "name": "jack1014-001-测试开发提升课01"
        }

        self.response=self.Course_api.query_course_list(query_data=query_data,
            token=self.response.json().get("token"))
        TestContractAPI.course_id=self.response.json().get("rows")[0].get("id")
        assert_common(self.response)

    def test03_upload_contract(self):
        file_path=f"{project_path}/data/读书屋接口用例.xlsx"
        self.response=self.contract_api.upload_contract(
            file_path=file_path,
            token=self.response.json().get("token"),
        )
        print(self.response.json())
        TestContractAPI.fileName=self.response.json().get("fileName")
        assert_common(self.response)

    def test04_add_contract(self):
        self.response=self.contract_api.add_contract(
            token=self.response.json().get("token"),
            contract_data={
                "name":"测试888",
                "phone":"13610145001",
                "contractNo":f"HT101014{randint(1000,9999)}",
                "subject":"6",
                "courseId":TestContractAPI.course_id,
                "channel":"0",
                "activityId":77,
                "filename":TestContractAPI.fileName
            }
        )
        print(self.response.json())
        assert_common(self.response)

    def test05_query_contract_list(self):

        self.response=self.contract_api.query_contract_list(
            token=self.response.json().get("token"),
            phone={"13610145001"}
        )
        print(self.response.json()  )
        assert_common(self.response)