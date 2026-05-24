import requests
from config import *
class CourseAPI:
    # 新增接口
    def add_course_data(self,add_course_data,token):
        return requests.post(f"{base_url}/api/clues/course",
                             json=add_course_data,
                             headers={"Authorization":token})
    def query_course_list(self,token,query_data):
        return requests.get(f"{base_url}/api/clues/course/list",
                            headers={"Authorization": token},
                            params=query_data)
    #修改课程
    def query_course(self):
        pass
    #删除课程
    def edit_course(self):
        pass
