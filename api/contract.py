#封装合同
import requests
from config import *
class ContractAPI:
    #合同上传
    def upload_contract(self,token,file_path):
        return requests.post(f"{base_url}/api/common/upload",
                             headers={"Authorization":token},
                             files={"file":open(file_path,"rb")}
                             )
    #新增合同
    def add_contract(self,token,contract_data):
        return requests.post(f"{base_url}/api/contract",
                             json=contract_data,
                             headers={"Authorization":token},)
    #查询合同列表
    def query_contract_list(self,token,phone):
        return requests.get(f"{base_url}/api/contract/list",
                            headers={"Authorization":token},
                            params={"phone":phone})
    #删除合同
    def edit_contract(self):
        pass