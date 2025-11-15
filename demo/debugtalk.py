import yaml
import hashlib

def read_extract(key,index=None):

    try:
        with open('extract.yaml','r',encoding='utf-8') as f:
            data = yaml.safe_load(f)
        value = data.get(key)
        if isinstance(value,list) and index is not None:
            return value[int(index)]
        return value
    except Exception as e:
        print(f'文件读取出现错误:{e}')
        return None

#MD5加密
def md5_encrypt(password):
    """使用 MD5 加密密码，不可逆。"""
    md5 = hashlib.md5()
    md5.update(password.encode('utf-8'))#更新哈希对象，加密
    return md5.hexdigest() #返回32位16进制的加密值


