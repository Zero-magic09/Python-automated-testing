"""
断言模块
实现三层断言体系：响应码、响应内容、业务逻辑
"""

import json
import jsonpath
import requests
from typing import Any, Union
from utils.logger import log


class Assertions:
    """断言类"""
    
    @staticmethod
    def assert_status_code(response: requests.Response, expected_code: int, msg: str = None):
        """
        断言HTTP状态码
        
        Args:
            response: 响应对象
            expected_code: 期望的状态码
            msg: 自定义错误消息
        """
        actual_code = response.status_code
        error_msg = msg or f"状态码断言失败: 期望{expected_code}, 实际{actual_code}"
        
        log.info(f"断言状态码: 期望={expected_code}, 实际={actual_code}")
        assert actual_code == expected_code, error_msg
        log.success(f"✓ 状态码断言通过: {actual_code}")
    
    @staticmethod
    def assert_in_text(response: requests.Response, expected_text: str, msg: str = None):
        """
        断言响应文本包含指定内容
        
        Args:
            response: 响应对象
            expected_text: 期望包含的文本
            msg: 自定义错误消息
        """
        actual_text = response.text
        error_msg = msg or f"文本包含断言失败: '{expected_text}' 不在响应中"
        
        log.info(f"断言文本包含: '{expected_text}'")
        assert expected_text in actual_text, error_msg
        log.success(f"✓ 文本包含断言通过")
    
    @staticmethod
    def assert_json_value(response: requests.Response, json_path: str, expected_value: Any, msg: str = None):
        """
        断言JSON响应中指定路径的值
        
        Args:
            response: 响应对象
            json_path: JSONPath表达式，如 '$.data.id'
            expected_value: 期望的值
            msg: 自定义错误消息
        """
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        # 使用jsonpath提取值
        if json_path == '$':
            actual_values = [json_data]
        else:
            actual_values = jsonpath.jsonpath(json_data, json_path)
        
        if not actual_values:
            raise AssertionError(f"JSONPath '{json_path}' 未找到任何匹配")
        
        actual_value = actual_values[0]
        error_msg = msg or f"JSON值断言失败: 路径={json_path}, 期望={expected_value}, 实际={actual_value}"
        
        log.info(f"断言JSON值: {json_path} => 期望={expected_value}, 实际={actual_value}")
        assert actual_value == expected_value, error_msg
        log.success(f"✓ JSON值断言通过")
    
    @staticmethod
    def assert_json_contains(response: requests.Response, json_path: str, expected_item: Any, msg: str = None):
        """
        断言JSON数组包含指定元素
        
        Args:
            response: 响应对象
            json_path: JSONPath表达式
            expected_item: 期望包含的元素
            msg: 自定义错误消息
        """
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        actual_values = jsonpath.jsonpath(json_data, json_path)
        
        if not actual_values:
            raise AssertionError(f"JSONPath '{json_path}' 未找到任何匹配")
        
        actual_list = actual_values[0] if isinstance(actual_values[0], list) else actual_values
        error_msg = msg or f"JSON包含断言失败: {expected_item} 不在 {json_path} 中"
        
        log.info(f"断言JSON包含: {json_path} 包含 {expected_item}")
        assert expected_item in actual_list, error_msg
        log.success(f"✓ JSON包含断言通过")
    
    @staticmethod
    def assert_json_length(response: requests.Response, json_path: str, expected_length: int, msg: str = None):
        """
        断言JSON数组长度
        
        Args:
            response: 响应对象
            json_path: JSONPath表达式
            expected_length: 期望的长度
            msg: 自定义错误消息
        """
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        if json_path == '$':
            actual_values = [json_data]
        else:
            actual_values = jsonpath.jsonpath(json_data, json_path)
        
        if not actual_values:
            raise AssertionError(f"JSONPath '{json_path}' 未找到任何匹配")
        
        actual_list = actual_values[0] if isinstance(actual_values[0], list) else actual_values
        actual_length = len(actual_list)
        error_msg = msg or f"JSON长度断言失败: 期望={expected_length}, 实际={actual_length}"
        
        log.info(f"断言JSON长度: {json_path} => 期望={expected_length}, 实际={actual_length}")
        assert actual_length == expected_length, error_msg
        log.success(f"✓ JSON长度断言通过")
    
    @staticmethod
    def assert_response_time(response: requests.Response, max_time: float, msg: str = None):
        """
        断言响应时间
        
        Args:
            response: 响应对象
            max_time: 最大响应时间（秒）
            msg: 自定义错误消息
        """
        actual_time = response.elapsed.total_seconds()
        error_msg = msg or f"响应时间断言失败: 期望<{max_time}s, 实际={actual_time}s"
        
        log.info(f"断言响应时间: 最大={max_time}s, 实际={actual_time}s")
        assert actual_time <= max_time, error_msg
        log.success(f"✓ 响应时间断言通过: {actual_time}s")
    
    @staticmethod
    def assert_json_schema(response: requests.Response, schema: dict, msg: str = None):
        """
        断言JSON响应符合指定的Schema结构
        
        Args:
            response: 响应对象
            schema: JSON Schema字典
            msg: 自定义错误消息
            
        使用示例:
            schema = {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "title": {"type": "string"}
                },
                "required": ["id", "title"]
            }
            assertions.assert_json_schema(response, schema)
        """
        try:
            from jsonschema import validate, ValidationError
        except ImportError:
            raise AssertionError("需要安装 jsonschema 库: pip install jsonschema")
        
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        try:
            validate(instance=json_data, schema=schema)
            log.success("✓ JSON Schema验证通过")
        except ValidationError as e:
            error_msg = msg or f"Schema验证失败: {e.message}"
            log.error(f"Schema验证失败: {e.message}")
            raise AssertionError(error_msg)
    
    @staticmethod
    def assert_not_empty(response: requests.Response, json_path: str = "$", msg: str = None):
        """
        断言JSON响应不为空
        
        Args:
            response: 响应对象
            json_path: JSONPath表达式，默认为根
            msg: 自定义错误消息
        """
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        if json_path == '$':
            actual_values = [json_data]
        else:
            actual_values = jsonpath.jsonpath(json_data, json_path)
        
        if not actual_values:
            raise AssertionError(f"JSONPath '{json_path}' 未找到任何匹配")
        
        actual_value = actual_values[0]
        is_empty = (
            actual_value is None or
            (isinstance(actual_value, (list, dict, str)) and len(actual_value) == 0)
        )
        
        error_msg = msg or f"非空断言失败: {json_path} 的值为空"
        log.info(f"断言非空: {json_path}")
        assert not is_empty, error_msg
        log.success(f"✓ 非空断言通过")
    
    @staticmethod
    def assert_greater_than(response: requests.Response, json_path: str, min_value: float, msg: str = None):
        """
        断言JSON值大于指定值
        
        Args:
            response: 响应对象
            json_path: JSONPath表达式
            min_value: 最小值（不包含）
            msg: 自定义错误消息
        """
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        actual_values = jsonpath.jsonpath(json_data, json_path)
        
        if not actual_values:
            raise AssertionError(f"JSONPath '{json_path}' 未找到任何匹配")
        
        actual_value = actual_values[0]
        error_msg = msg or f"大于断言失败: {json_path}={actual_value}, 期望>{min_value}"
        
        log.info(f"断言大于: {json_path} > {min_value}")
        assert actual_value > min_value, error_msg
        log.success(f"✓ 大于断言通过: {actual_value} > {min_value}")
    
    @staticmethod
    def assert_between(response: requests.Response, json_path: str, min_value: float, max_value: float, msg: str = None):
        """
        断言JSON值在指定范围内
        
        Args:
            response: 响应对象
            json_path: JSONPath表达式
            min_value: 最小值（包含）
            max_value: 最大值（包含）
            msg: 自定义错误消息
        """
        try:
            json_data = response.json()
        except json.JSONDecodeError:
            raise AssertionError("响应不是有效的JSON格式")
        
        actual_values = jsonpath.jsonpath(json_data, json_path)
        
        if not actual_values:
            raise AssertionError(f"JSONPath '{json_path}' 未找到任何匹配")
        
        actual_value = actual_values[0]
        error_msg = msg or f"范围断言失败: {json_path}={actual_value}, 期望在[{min_value}, {max_value}]"
        
        log.info(f"断言范围: {min_value} <= {json_path} <= {max_value}")
        assert min_value <= actual_value <= max_value, error_msg
        log.success(f"✓ 范围断言通过: {min_value} <= {actual_value} <= {max_value}")


# 使用示例
if __name__ == "__main__":
    import requests
    
    # 模拟响应对象
    response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
    
    # 状态码断言
    Assertions.assert_status_code(response, 200)
    
    # 文本包含断言
    Assertions.assert_in_text(response, 'userId')
    
    # JSON值断言
    Assertions.assert_json_value(response, '$.userId', 1)
    
    # 响应时间断言
    Assertions.assert_response_time(response, 5.0)
    
    print("所有断言通过!")
