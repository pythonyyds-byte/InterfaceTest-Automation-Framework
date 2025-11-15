# # uv add requests
import requests
import yaml
'''#POST'''
# url = 'http://127.0.0.1:8787/dar/user/login'
#
# data = {
#     'user_name': 'test01',
#     'passwd': 'admin123'
# }
#
# response = requests.post(url, data=data)
#
# print(response.text)

'''
#GET'''
#
# url = 'http://127.0.0.1:8787/coupApply/cms/goodsList'
#
# params = {'msgType': 'getHandsetListOfCust', 'page': 1, 'size': 20}
#
# response = requests.get(url,params=params)
#
# print(response.text)

#session
# session = requests.session()
# url = 'http://127.0.0.1:8787/dar/user/login'
#
# data = {
#     'user_name': 'test01',
#     'passwd': 'admin123'
# }
# #完成登录
# session.post(url, data=data)
#
# #保持登录状态完成其他请求
# other_URL = ''
# response1 = session.get(other_URL)
# response2 = session.post(other_URL)



'''#YAML'''


# def read_yaml(filepath):
#     '''
#     读取YAML文件返回数据
#     filepath：YAML文件的路径
#     return：文件内容
#     '''
#     try:
#         with open(filepath,'r',encoding='utf-8') as f:
#             return yaml.safe_load(f)
#     except Exception as e:
#         print(f'文件读取出现错误:{e}')
#         return None
#
# def write_yaml(outpath,data):
#     if not isinstance(data,dict):
#         raise ValueError("写入的数据必须是字典类型")
#     with open(outpath,'a',encoding='utf-8') as f:
#         yaml.dump(data,f,allow_unicode = True)
#
#
# def send_request(method,url,data=None,headers = None):
#     try:
#         response = requests.request(method=method,
#                                     url= url,
#                                     data = data,
#                                     headers = headers,
#                                     verify = False)
#         return response
#     except Exception as e:
#         print(f"请求出错：{e}")
#         return None
#
# def main():
#     base_url = 'http://127.0.0.1:8787/'
#     yaml_data = read_yaml('test_case.yaml')
#     if not yaml_data:
#         return
#     base_info = yaml_data.get('base_info',{})
#     test_case = yaml_data.get('test_cases',[])
#     api_name = base_info.get('api_name')
#     url = base_url+base_info.get('url','')
#     method = base_info.get('method','get')
#     headers = base_info.get('headers',{})
#
#     for case in test_case:
#         case_name = case.get('case_name')
#
#         data = case.get('data',{})
#         validations = case.get('validations',[])
#         extract = case.get('extract',[])
#         print(f'执行测试用例：{case_name}')
#
#         response = send_request(method=method,
#                                 url=url,
#                                 data=data,
#                                 headers=headers,
#                                 )
#         token = response.json().get('token')
#         write_yaml('output.yaml',{'token':token})
#         if response:
#             response_text = response.text
#             for validation in validations:
#                 if 'contains' in validation:
#                     expected_text = validation['contains']
#                     assert expected_text in response_text,f"期望包含：{expected_text}"
#
#             print(f"用例'{case_name}'执行成功！")
#         else:
#             print(f"用例'{case_name}'执行失败！")
#
# main()

'''
jason序列
'''

import json

# data = {"message":"成功","code":200}
# #默认情况下，json.dumps 会将非 ASCI 字符转换为 Unicode 编码。为了正确显示中文，需要置ensure asci=False
# json_str = json.dumps(data,ensure_ascii=False)
# print(json_str)
# data = json.loads(json_str)
# print(data)


'''动态替换参数'''

import re
# import debugtalk
# def replace_placeholder(data):
#     """用实际值替换数据中的占位符。"""
#     # 编译正则表达式，用于匹配 ${函数名(参数)}格式的占位符
#     pattern = re.compile(r"\$\{(\w+)(\((.*?)\))?\}")
#
#     # 统一转换为字符串处理
#     if isinstance(data, dict):
#         data_str = str(data)
#     else:
#         data_str = data
#
#     # 正则表达式匹配占位符
#     matches = pattern.findall(data_str)
#     print(matches)
#     for func_name, _, args in matches:
#         # 获取函数对象
#         # func = globals().get(func_name)
#         #getattr按名称从debugtalk文件中获取函数+++
#         func = getattr(debugtalk,func_name,None)
#
#         if not func:
#             continue
#
#         # 执行函数
#         if args:
#             args_list = [arg.strip() for arg in args.split(',')]
#             value = func(*args_list)
#         else:
#             value = func()
#
#         placeholder = f"${{{func_name}({args})}}"
#         # 替换占位符
#         data_str = data_str.replace(placeholder,f'{value}')
#
#     return eval(data_str)
# with open('test_case.yaml','r',encoding='utf-8') as f:
#     data = yaml.safe_load(f)
#     print(replace_placeholder(data))

'''标记'''
import pytest
# #
# # pytest.main(["-vs","./test_cases","--reruns","2"])
# @pytest.mark.skip(reason='xxx')
# def test_1():
#     pass


'''数据驱动'''


# def read_yaml(file_path):
# 	with open(file_path,'r',encoding='utf-8') as f:
# 		return yaml.safe_load(f)
#
# class APIUtil:
#     @staticmethod
#     def get_case_info(yaml_file):
#         case_info = read_yaml(yaml_file)
#         url = str(case_info[0]['request']['url'])
#         method = str(case_info[0]['request']['method'])
#         headers = str(case_info[0]['request']['headers'])
#         data = str(case_info[0]['request']['data'])
#         return url,method,headers,data
#     @staticmethod
#     def send_request(yaml_file):
#         url, method, headers, data = APIUtil.get_case_info(yaml_file)
#
#         response = send_request(url = url,data =data,headers = headers,method=method)
#         return response
#
# @pytest.mark.parametrize('yaml_file',['test_case.yaml'])
# def test_login(yaml_file):
#     response = APIUtil.send_request(yaml_file)
#     assert response.json()['message']=='登录成功'
#     assert response.status_code == 200



'''redis'''
# #操作单机redis
# import redis
# #操作redis集群
# from redis.cluster import RedisCluster
# # 读取配置文件
# from configparser import ConfigParser
#
# class RedisClient:
#     def __init__(self):
#         self.config = {} #配置字典
#         self._init_config()
#         self.redis = self._connect() #建立连接
#     def _init_config(self):
#         #读取初始化配置
#         cf = ConfigParser()
#         cf.read("redis.ini", encoding="utf-8")
#         self.config = {
#             'host': cf.get('redis', 'host'),
#             'port': cf.get('redis','port'),
#             'username': cf.get('redis', 'username'),
#             'password': cf.get('redis','password'),
#             'db': cf.get('redis','db'),
#             'nodes': cf.get('redis', 'nodes', fallback='')
#         }
#     def _connect(self):
#         '''建立redis连接'''
#         try:
#             if self.config['nodes']:
#                 #集群模式，解析节点
#                 nodes = self._parse_cluster_nodes()
#
#                 return RedisCluster(startup_nodes=nodes)
#             else:
#                 #单节点模式
#                 pool = redis.ConnectionPool(
#                     host = self.config['host'],
#                     port=self.config['port'],
#                     username=self.config['username'],
#                     password=self.config['password'],
#                     db=self.config['db'],
#                 )
#                 return redis.Redis(connection_pool=pool)
#         except Exception as e:
#             print(f"Redis连接失败：{e}")
#             raise e
#
#     def _parse_cluster_nodes(self):
#         nodes = []
#         # 例: "127.0.0.1:7000,127.0.0.1:7001"
#         for node in self.config['nodes'].split(','):
#             host, port = node.split(':')
#             nodes.append({"host": host, "port": port})
#         return nodes
#
#     def get(self,key):
#         try:
#             value = self.redis.get(key)
#             if isinstance(value,bytes):
#                 value = value.decode('utf-8')
#             return value
#         except Exception as e:
#             self._handle_error(e)
#             return None
#     def set(self,key,value,expire = None):
#         '''设置数据'''
#         try:
#             return self.redis.set(key,value,ex=expire)
#         except Exception as e:
#             self._handle_error(e)
#
#     @classmethod
#     def _handle_error(cls,e):
#         '''统一异常处理'''
#         if "MOVED" in str(e):
#             print("请检查Redis是否使用了集群模式或主从复制")
#             print("数据被迁移到了另外一个Redis实例")
#         print(f"Redis操作错误:{e}")
#         raise e
#
# redis_client = RedisClient()
#
# value = redis_client.get("test_key")
# print(value)
# redis_client.set("test_key","test_value",expire=300)

dic = {1:1,2:4,3:2}
sdic = sorted(dic.items(), key=lambda it: it[1], reverse=True)

print(sdic[0])