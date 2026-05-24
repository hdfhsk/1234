import json

from config import project_path


def assert_common(response,status_code=200,code=200,msg="成功"):
    assert response.status_code==status_code
    assert response.json().get("code")==code
    assert msg in response.text
#封装jjson文件
#将读到的json文件数据转换由[{}]转化为[()]
def read_json(file_path):
    test_data=[]
    with open(file_path,"r",encoding="utf-8") as f:
        json_data=json.load(f)
        for data in json_data:
           test_data.append(tuple(data.values()))
    return test_data
if __name__ == '__main__':
    print(read_json(f"{project_path}/data/login.json"))