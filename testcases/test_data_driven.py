"""
数据驱动测试模块
"""
import pytest
import allure
from testcases.base_test import BaseTestCase
from utils.yaml_handler import YamlHandler
from pathlib import Path

# Load test data from YAML
yaml_path = Path(__file__).parent.parent / 'data' / 'api_test_cases.yaml'
handler = YamlHandler(str(yaml_path))
all_data = handler.read_yaml()

def get_test_cases(module_name):
    return all_data.get(module_name, [])

@allure.epic("接口自动化测试")
@allure.feature("数据驱动测试")
class TestDataDriven(BaseTestCase):
    """数据驱动测试类 - 继承 BaseTestCase"""
    @allure.story("文章数据驱动")
    @pytest.mark.parametrize("case", get_test_cases('posts_test'))
    def test_posts_ddt(self, client, assertions, case):
        self._run_case(client, assertions, case)

    @allure.story("用户数据驱动")
    @pytest.mark.parametrize("case", get_test_cases('users_test'))
    def test_users_ddt(self, client, assertions, case):
        self._run_case(client, assertions, case)

    @allure.story("评论数据驱动")
    @pytest.mark.parametrize("case", get_test_cases('comments_test'))
    def test_comments_ddt(self, client, assertions, case):
        self._run_case(client, assertions, case)
        
    @allure.story("待办数据驱动")
    @pytest.mark.parametrize("case", get_test_cases('todos_test'))
    def test_todos_ddt(self, client, assertions, case):
        self._run_case(client, assertions, case)

    @allure.story("相册数据驱动")
    @pytest.mark.parametrize("case", get_test_cases('albums_test'))
    def test_albums_ddt(self, client, assertions, case):
        self._run_case(client, assertions, case)

    def _run_case(self, client, assertions, case):
        allure.dynamic.title(case['case_name'])
        
        # Prepare request args
        method = case['method']
        url = case['url']
        kwargs = {}
        if 'data' in case:
            kwargs['json'] = case['data']
        if 'params' in case:
            kwargs['params'] = case['params']
            
        with allure.step(f"Request: {method} {url}"):
            if method.upper() == 'GET':
                response = client.get(url, **kwargs)
            elif method.upper() == 'POST':
                response = client.post(url, **kwargs)
            elif method.upper() == 'PUT':
                response = client.put(url, **kwargs)
            elif method.upper() == 'DELETE':
                response = client.delete(url, **kwargs)
            elif method.upper() == 'PATCH':
                response = client.patch(url, **kwargs)
            else:
                pytest.fail(f"Unsupported method: {method}")

        expected = case.get('expected', {})
        
        with allure.step("Verify response"):
            # Status code verify
            if 'status_code' in expected:
                assertions.assert_status_code(response, expected['status_code'])
            
            # JSON length verify
            if 'json_length' in expected:
                assertions.assert_json_length(response, '$', expected['json_length'])
            
            # JSON path verify
            if 'json_path' in expected:
                for item in expected['json_path']:
                    assertions.assert_json_value(response, item['path'], item['value'])
