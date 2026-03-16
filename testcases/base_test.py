"""
测试基类模块
提供公共的 fixture 和通用方法，减少测试类代码重复
"""

import pytest
import allure
from core.http_client import HttpClient
from core.assertions import Assertions
from utils.logger import log


class BaseTestCase:
    """
    测试基类
    
    所有测试类应该继承此基类，自动获得以下能力：
    - HTTP 客户端（class 级别，整个测试类共享）
    - 断言工具实例
    - 通用的测试辅助方法
    
    使用示例:
        class TestMyAPI(BaseTestCase):
            def test_example(self, client, assertions):
                response = client.get('/api/example')
                assertions.assert_status_code(response, 200)
    """
    
    @pytest.fixture(scope='class')
    def client(self):
        """
        HTTP 客户端 fixture (class 级别)
        
        整个测试类共享同一个客户端实例，测试类结束后自动关闭
        """
        log.info("BaseTestCase: 创建 HTTP 客户端")
        _client = HttpClient()
        yield _client
        _client.close()
        log.info("BaseTestCase: 关闭 HTTP 客户端")
    
    @pytest.fixture(scope='class')
    def assertions(self):
        """
        断言工具 fixture (class 级别)
        
        提供统一的断言方法集合
        """
        return Assertions()
    
    @pytest.fixture(scope='function')
    def fresh_client(self):
        """
        新鲜的 HTTP 客户端 fixture (function 级别)
        
        每个测试函数获得独立的客户端实例，适用于需要隔离的场景
        """
        log.info("BaseTestCase: 创建独立 HTTP 客户端")
        _client = HttpClient()
        yield _client
        _client.close()
        log.info("BaseTestCase: 关闭独立 HTTP 客户端")
    
    # ==================== 通用辅助方法 ====================
    
    def log_step(self, step_name: str):
        """
        记录测试步骤（同时在日志和 Allure 中显示）
        
        Args:
            step_name: 步骤名称
        """
        log.info(f"执行步骤: {step_name}")
        return allure.step(step_name)
    
    def attach_data(self, name: str, data: str, attachment_type=allure.attachment_type.TEXT):
        """
        附加数据到 Allure 报告
        
        Args:
            name: 附件名称
            data: 附件内容
            attachment_type: 附件类型
        """
        allure.attach(data, name=name, attachment_type=attachment_type)
    
    def skip_if(self, condition: bool, reason: str):
        """
        条件跳过测试
        
        Args:
            condition: 跳过条件
            reason: 跳过原因
        """
        if condition:
            pytest.skip(reason)
    
    def fail_with(self, message: str):
        """
        主动失败测试
        
        Args:
            message: 失败信息
        """
        pytest.fail(message)


# 使用示例
if __name__ == "__main__":
    print("BaseTestCase 模块加载成功")
    print("使用方式: class TestXXX(BaseTestCase): ...")
