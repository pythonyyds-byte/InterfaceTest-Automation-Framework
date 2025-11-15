# import requests
# url = 'http://127.0.0.1:8787/dar/user/login'
# headers = {'Content-Type':'application/x-www-form-urlencoded'}
# data={'username':'testuser','password':'testpass'}
#
# response = requests.post(url,headers = headers,data=data)
# print(response.status_code)
# print(response.text)


import requests
url = 'http://127.0.0.1:8787/coupApply/cms/goodsList'
params = {'msgType': 'getHandsetListOfCust', 'page': 1, 'size': 20}
response = requests.get(url,params=params)
print(response.text)