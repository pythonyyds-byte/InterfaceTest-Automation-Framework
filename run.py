import shutil
import pytest
import os
import webbrowser
from conf.setting import REPORT_TYPE  # 从配置里面读取报告的风格类型

if __name__ == '__main__':

    if REPORT_TYPE == 'allure':  # allure风格的测试报告

        # 显示print输出，详细信息，测试结果导出为allure和保存地址，测试用例目录，执行前清空allure历史数据，生成JUnit XML报告
        pytest.main(
            ['-s', '-v', '--alluredir=./report/temp', './testcase', '--clean-alluredir',
             '--junitxml=./report/results.xml'])

        shutil.copy('./environment.xml', './report/temp')

        # 执行系统命令启动 Allure 本地服务，自动生成并展示可视化测试报告网站。
        os.system('allure serve ./report/temp')

    elif REPORT_TYPE == 'tm':  # tm风格的报告

        # 显示详细输出，指定HTML报告的名称    指定报告的目录
        pytest.main(['-vs', '--pytest-tmreport-name=testReport.html', '--pytest-tmreport-path=./report/tmreport'])

        # 测试结束后自动在浏览器打开 HTML 测试报告。
        webbrowser.open_new_tab(os.getcwd() + '/report/tmreport/testReport.html')