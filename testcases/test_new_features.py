"""
新功能演示测试
展示框架优化后的新功能：BaseTestCase、Token认证、Schema验证、性能指标
"""

import pytest
import allure
from testcases.base_test import BaseTestCase


@allure.epic("接口自动化测试")
@allure.feature("新功能演示")
class TestNewFeatures(BaseTestCase):
    """新功能演示测试类 - 继承自 BaseTestCase"""
    
    # ==================== JSON Schema 验证演示 ====================
    
    @allure.story("JSON Schema 验证")
    @allure.title("验证文章结构符合 Schema")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_post_schema_validation(self, client, assertions):
        """演示 JSON Schema 验证功能"""
        # 定义文章的 Schema
        post_schema = {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "userId": {"type": "integer"},
                "title": {"type": "string"},
                "body": {"type": "string"}
            },
            "required": ["id", "userId", "title", "body"]
        }
        
        with allure.step("获取单篇文章"):
            response = client.get('/posts/1')
        
        with allure.step("验证响应结构符合 Schema"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_schema(response, post_schema)
        
        print("✅ JSON Schema 验证通过")
    
    # ==================== 新增断言方法演示 ====================
    
    @allure.story("新增断言方法")
    @allure.title("验证非空、数值范围断言")
    @allure.severity(allure.severity_level.NORMAL)
    def test_new_assertions(self, client, assertions):
        """演示新增的断言方法"""
        with allure.step("获取用户列表"):
            response = client.get('/users')
        
        with allure.step("验证响应非空"):
            assertions.assert_status_code(response, 200)
            assertions.assert_not_empty(response)
        
        with allure.step("获取单个用户"):
            response = client.get('/users/1')
        
        with allure.step("验证ID值大于0"):
            assertions.assert_greater_than(response, '$.id', 0)
        
        with allure.step("验证ID在有效范围内"):
            assertions.assert_between(response, '$.id', 1, 10)
        
        print("✅ 新增断言方法验证通过")
    
    # ==================== 性能指标演示 ====================
    
    @allure.story("性能指标统计")
    @allure.title("统计多次请求性能")
    @allure.severity(allure.severity_level.NORMAL)
    def test_performance_metrics(self, client, assertions):
        """演示性能指标收集功能"""
        # 重置指标
        client.reset_metrics()
        
        with allure.step("执行多次请求"):
            for i in range(1, 4):
                response = client.get(f'/posts/{i}')
                assertions.assert_status_code(response, 200)
        
        with allure.step("获取性能指标"):
            metrics = client.get_metrics()
            
            # 附加到 Allure 报告
            import json
            allure.attach(
                json.dumps(metrics, ensure_ascii=False, indent=2),
                name="性能指标统计",
                attachment_type=allure.attachment_type.JSON
            )
        
        with allure.step("验证指标数据"):
            assert metrics['total_requests'] == 3
            assert metrics['successful_requests'] == 3
            assert metrics['avg_time'] > 0
        
        print(f"✅ 性能指标: 总请求{metrics['total_requests']}次, "
              f"平均耗时{metrics['avg_time']:.3f}s")
    
    # ==================== 请求钩子演示 ====================
    
    @allure.story("请求钩子")
    @allure.title("使用钩子记录请求信息")
    @allure.severity(allure.severity_level.NORMAL)
    def test_request_hooks(self, fresh_client, assertions):
        """演示请求/响应钩子功能"""
        # 使用 fresh_client 获取独立的客户端实例
        request_log = []
        response_log = []
        
        # 定义钩子函数
        def log_request(method, url, kwargs):
            request_log.append(f"{method} {url}")
        
        def log_response(response):
            response_log.append(response.status_code)
        
        with allure.step("注册钩子"):
            fresh_client.add_request_hook(log_request)
            fresh_client.add_response_hook(log_response)
        
        with allure.step("执行请求"):
            response = fresh_client.get('/posts/1')
            assertions.assert_status_code(response, 200)
        
        with allure.step("验证钩子执行"):
            assert len(request_log) == 1
            assert 'GET' in request_log[0]
            assert response_log[0] == 200
        
        print(f"✅ 钩子记录: {request_log[0]} -> {response_log[0]}")
    
    # ==================== Token 认证演示 ====================
    
    @allure.story("Token 认证")
    @allure.title("设置和清除 Token")
    @allure.severity(allure.severity_level.NORMAL)
    def test_token_authentication(self, fresh_client, assertions):
        """演示 Token 认证功能"""
        with allure.step("设置 Bearer Token"):
            fresh_client.set_bearer_token("test-jwt-token-12345")
            assert 'Authorization' in fresh_client.session.headers
            assert 'Bearer' in fresh_client.session.headers['Authorization']
        
        with allure.step("设置 API Key"):
            fresh_client.set_api_key("my-api-key-secret")
            assert 'X-API-Key' in fresh_client.session.headers
        
        with allure.step("清除认证信息"):
            fresh_client.clear_auth()
            assert 'Authorization' not in fresh_client.session.headers
            assert 'X-API-Key' not in fresh_client.session.headers
        
        print("✅ Token 认证功能验证通过")


if __name__ == "__main__":
    pytest.main(['-v', '-s', __file__])
