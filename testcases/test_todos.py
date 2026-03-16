"""
待办事项接口测试模块
测试 JSONPlaceholder 的 /todos 端点
"""

import pytest
import allure
from testcases.base_test import BaseTestCase

@allure.epic("接口自动化测试")
@allure.feature("待办事项接口")
class TestTodos(BaseTestCase):
    """待办事项接口测试类 - 继承 BaseTestCase"""
    @allure.story("获取所有待办")
    @allure.title("验证待办总数")
    def test_get_all_todos(self, client, assertions):
        with allure.step("获取所有待办事项"):
            response = client.get('/todos')
            assertions.assert_status_code(response, 200)
            assertions.assert_json_length(response, '$', 200)

    @allure.story("获取单个待办")
    @allure.title("获取待办详情")
    def test_get_todo_1(self, client, assertions):
        with allure.step("获取待办ID=1"):
            response = client.get('/todos/1')
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, '$.id', 1)
            assertions.assert_json_value(response, '$.completed', False)

    @allure.story("按状态筛选")
    @allure.title("按完成状态筛选")
    @pytest.mark.parametrize("status", [True, False])
    def test_filter_todos(self, client, assertions, status):
        allure.dynamic.title(f"筛选待办: 完成状态={status}")
        response = client.get('/todos', params={'completed': str(status).lower()})
        assertions.assert_status_code(response, 200)
        
        data = response.json()
        assert len(data) > 0
        for item in data[:5]: # Check first 5 items
            assert item['completed'] == status

    @allure.story("用户待办")
    @allure.title("获取用户待办")
    @pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
    def test_user_todos(self, client, assertions, user_id):
        allure.dynamic.title(f"获取用户{user_id}的待办")
        response = client.get('/todos', params={'userId': user_id})
        assertions.assert_status_code(response, 200)
        
        data = response.json()
        assert len(data) == 20 # Each user has 20 todos
        for item in data:
            assert item['userId'] == user_id
