"""
演示用测试文件 - 故意包含失败用例
用于答辩时展示 Allure 报告的错误定位能力
"""

import pytest
import allure
from testcases.base_test import BaseTestCase


@allure.epic("答辩演示")
@allure.feature("失败用例展示")
@allure.suite("失败场景演示")
class TestDemoFailures(BaseTestCase):
    """演示失败场景的测试类 - 继承 BaseTestCase"""

    # ==================== 失败场景1: 状态码断言失败 ====================
    
    @allure.story("状态码断言失败")
    @allure.title("演示: 期望404但实际返回200")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_wrong_status_code(self, client, assertions):
        """
        这个测试故意期望一个错误的状态码，用于演示状态码断言失败的场景
        """
        with allure.step("发送请求到存在的资源"):
            response = client.get('/posts/1')
        
        with allure.step("故意断言错误的状态码 (期望404，实际200)"):
            # 故意写错：期望404，但实际会返回200
            assertions.assert_status_code(response, 404)

    # ==================== 失败场景2: JSON值断言失败 ====================
    
    @allure.story("JSON值断言失败")
    @allure.title("演示: 验证错误的用户名")
    @allure.severity(allure.severity_level.NORMAL)
    def test_wrong_json_value(self, client, assertions):
        """
        这个测试故意期望错误的JSON值，展示如何定位数据不匹配问题
        """
        with allure.step("获取用户1的信息"):
            response = client.get('/users/1')
        
        with allure.step("验证状态码"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("故意断言错误的用户名 (期望'张三'，实际'Leanne Graham')"):
            # 故意写错：期望中文名，但实际是英文名
            assertions.assert_json_value(response, '$.name', '张三')

    # ==================== 失败场景3: 响应时间超时 ====================
    
    @allure.story("响应时间断言失败")
    @allure.title("演示: 响应时间超过阈值")
    @allure.severity(allure.severity_level.MINOR)
    def test_response_timeout(self, client, assertions):
        """
        这个测试设置一个不合理的超时阈值，展示性能问题的定位
        """
        with allure.step("获取所有文章列表"):
            response = client.get('/posts')
        
        with allure.step("验证状态码"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("故意设置极短的响应时间阈值 (0.001秒)"):
            # 故意设置不可能达到的阈值
            assertions.assert_response_time(response, 0.001)

    # ==================== 失败场景4: 资源不存在 ====================
    
    @allure.story("资源不存在")
    @allure.title("演示: 请求不存在的资源")
    @allure.severity(allure.severity_level.NORMAL)
    def test_resource_not_found(self, client, assertions):
        """
        这个测试请求一个不存在的资源，展示 404 错误的定位
        """
        with allure.step("请求不存在的文章ID"):
            response = client.get('/posts/99999')
        
        with allure.step("故意期望200状态码 (实际应返回404)"):
            # JSONPlaceholder 对不存在的资源返回空对象和200
            # 但我们故意断言它应该有特定数据
            assertions.assert_json_value(response, '$.title', '这是不存在的标题')

    # ==================== 失败场景5: 数据格式验证失败 ====================
    
    @allure.story("数据格式验证")
    @allure.title("演示: 验证列表长度错误")
    @allure.severity(allure.severity_level.NORMAL)
    def test_wrong_data_length(self, client, assertions):
        """
        这个测试故意验证错误的数据长度，展示业务逻辑验证失败
        """
        with allure.step("获取所有用户"):
            response = client.get('/users')
        
        with allure.step("验证状态码"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("故意断言错误的用户数量 (期望100，实际10)"):
            # JSONPlaceholder 只有10个用户，但我们期望100个
            assertions.assert_json_length(response, '$', 100)

    # ==================== 失败场景6: JSON包含断言失败 ====================
    
    @allure.story("JSON包含断言失败")
    @allure.title("演示: 数组不包含指定元素")
    @allure.severity(allure.severity_level.NORMAL)
    def test_json_not_contains(self, client, assertions):
        """
        这个测试验证数组是否包含某个不存在的元素
        """
        with allure.step("获取所有文章"):
            response = client.get('/posts')
        
        with allure.step("验证状态码"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("故意断言数组包含不存在的元素"):
            # 尝试验证数组包含一个不存在的文章
            fake_post = {"id": 9999, "title": "不存在的文章"}
            assertions.assert_json_contains(response, '$', fake_post)

    # ==================== 失败场景7: 文本包含断言失败 ====================
    
    @allure.story("文本包含断言失败")
    @allure.title("演示: 响应不包含指定文本")
    @allure.severity(allure.severity_level.NORMAL)
    def test_text_not_contains(self, client, assertions):
        """
        这个测试验证响应文本是否包含某个不存在的字符串
        """
        with allure.step("获取用户信息"):
            response = client.get('/users/1')
        
        with allure.step("验证状态码"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("故意断言响应包含不存在的文本"):
            # 响应中不会包含中文，故意断言失败
            assertions.assert_in_text(response, '这是不存在的中文内容')

    # ==================== 成功用例作为对比 ====================
    
    @allure.story("正常通过的用例")
    @allure.title("演示: 正确的断言 (对比用)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_success_for_comparison(self, client, assertions):
        """
        这是一个正常通过的用例，用于与失败用例形成对比
        """
        with allure.step("获取文章详情"):
            response = client.get('/posts/1')
        
        with allure.step("验证状态码为200"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("验证文章ID为1"):
            assertions.assert_json_value(response, '$.id', 1)
        
        with allure.step("验证响应时间在合理范围内"):
            assertions.assert_response_time(response, 5.0)


if __name__ == "__main__":
    pytest.main(['-v', '-s', __file__])
