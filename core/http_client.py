"""
HTTP请求客户端封装
基于 requests 库实现
支持请求重试、Allure报告附件、请求钩子和性能统计
"""

import json
import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Dict, Any, Optional, Callable, List
import allure
from utils.logger import log
from config.config import config


class HttpClient:
    """HTTP请求客户端类"""
    
    def __init__(self, base_url: str = None):
        """
        初始化HTTP客户端
        
        Args:
            base_url: API基础URL，不传则使用配置文件中的URL
        """
        self.base_url = base_url or config.base_url
        self.session = requests.Session()
        self.timeout = config.timeout
        
        # 请求/响应钩子
        self._request_hooks: List[Callable] = []
        self._response_hooks: List[Callable] = []
        
        # 性能指标统计
        self._metrics = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'total_time': 0.0,
            'min_time': float('inf'),
            'max_time': 0.0,
            'status_codes': {}
        }
        
        # 配置重试策略
        retry_strategy = Retry(
            total=config.retry,  # 最大重试次数
            backoff_factor=0.5,  # 重试间隔: 0.5, 1, 2, 4...
            status_forcelist=[500, 502, 503, 504],  # 需要重试的状态码
            allowed_methods=["GET", "POST", "PUT", "DELETE", "PATCH"]  # 允许重试的方法
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        log.info(f"已启用请求重试机制: 最大重试{config.retry}次")
        
        # 设置默认请求头
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'AutoTestFramework/1.0'
        })
    
    # ==================== 钩子机制 ====================
    
    def add_request_hook(self, hook: Callable[[str, str, dict], None]):
        """
        添加请求前置钩子
        
        钩子函数签名: hook(method: str, url: str, kwargs: dict) -> None
        可以在钩子中修改请求参数
        
        Args:
            hook: 钩子函数
        """
        self._request_hooks.append(hook)
        log.debug(f"添加请求钩子: {hook.__name__}")
    
    def add_response_hook(self, hook: Callable[[requests.Response], None]):
        """
        添加响应后置钩子
        
        钩子函数签名: hook(response: Response) -> None
        可以用于日志记录、监控等
        
        Args:
            hook: 钩子函数
        """
        self._response_hooks.append(hook)
        log.debug(f"添加响应钩子: {hook.__name__}")
    
    def clear_hooks(self):
        """清除所有钩子"""
        self._request_hooks.clear()
        self._response_hooks.clear()
        log.debug("已清除所有钩子")
    
    def _execute_request_hooks(self, method: str, url: str, kwargs: dict):
        """执行所有请求钩子"""
        for hook in self._request_hooks:
            try:
                hook(method, url, kwargs)
            except Exception as e:
                log.warning(f"请求钩子执行失败: {e}")
    
    def _execute_response_hooks(self, response: requests.Response):
        """执行所有响应钩子"""
        for hook in self._response_hooks:
            try:
                hook(response)
            except Exception as e:
                log.warning(f"响应钩子执行失败: {e}")
    
    # ==================== 性能指标 ====================
    
    def get_metrics(self) -> Dict[str, Any]:
        """
        获取性能指标统计
        
        Returns:
            包含请求统计信息的字典
        """
        metrics = self._metrics.copy()
        if metrics['total_requests'] > 0:
            metrics['avg_time'] = metrics['total_time'] / metrics['total_requests']
        else:
            metrics['avg_time'] = 0.0
        if metrics['min_time'] == float('inf'):
            metrics['min_time'] = 0.0
        return metrics
    
    def reset_metrics(self):
        """重置性能指标"""
        self._metrics = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'total_time': 0.0,
            'min_time': float('inf'),
            'max_time': 0.0,
            'status_codes': {}
        }
        log.debug("已重置性能指标")
    
    def _update_metrics(self, response: requests.Response, elapsed: float):
        """更新性能指标"""
        self._metrics['total_requests'] += 1
        self._metrics['total_time'] += elapsed
        self._metrics['min_time'] = min(self._metrics['min_time'], elapsed)
        self._metrics['max_time'] = max(self._metrics['max_time'], elapsed)
        
        status_code = response.status_code
        self._metrics['status_codes'][status_code] = \
            self._metrics['status_codes'].get(status_code, 0) + 1
        
        if 200 <= status_code < 300:
            self._metrics['successful_requests'] += 1
        else:
            self._metrics['failed_requests'] += 1
    
    
    def _send_request(self, method: str, url: str, **kwargs) -> requests.Response:
        """
        发送HTTP请求(内部方法)
        
        Args:
            method: 请求方法(GET/POST/PUT/DELETE)
            url: 请求URL
            **kwargs: requests库支持的其他参数
            
        Returns:
            响应对象
        """
        # 拼接完整URL
        full_url = url if url.startswith('http') else self.base_url + url
        
        # 设置超时
        if 'timeout' not in kwargs:
            kwargs['timeout'] = self.timeout
        
        # 执行请求钩子
        self._execute_request_hooks(method, full_url, kwargs)
        
        # 记录请求日志
        log.info(f"发送{method}请求: {full_url}")
        if 'params' in kwargs:
            log.debug(f"请求参数: {kwargs['params']}")
        if 'json' in kwargs:
            log.debug(f"请求体(JSON): {kwargs['json']}")
        if 'data' in kwargs:
            log.debug(f"请求体(Data): {kwargs['data']}")
        
        # 记录开始时间
        start_time = time.time()
        
        try:
            response = self.session.request(method, full_url, **kwargs)
            
            # 计算耗时并更新指标
            elapsed = time.time() - start_time
            self._update_metrics(response, elapsed)
            
            # 执行响应钩子
            self._execute_response_hooks(response)
            
            # 记录响应日志
            log.info(f"响应状态码: {response.status_code}")
            log.debug(f"响应内容: {response.text[:500]}...")  # 只显示前500字符
            
            # 附加请求信息到Allure报告
            request_info = {
                "method": method,
                "url": full_url,
                "headers": dict(self.session.headers),
                "params": kwargs.get('params'),
                "body": kwargs.get('json') or kwargs.get('data')
            }
            allure.attach(
                json.dumps(request_info, ensure_ascii=False, indent=2),
                name="请求详情",
                attachment_type=allure.attachment_type.JSON
            )
            
            # 附加响应信息到Allure报告
            try:
                response_body = response.json()
            except Exception:
                response_body = response.text[:2000]  # 截取前2000字符
            
            response_info = {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "body": response_body,
                "elapsed_time": f"{elapsed:.3f}s"
            }
            allure.attach(
                json.dumps(response_info, ensure_ascii=False, indent=2),
                name="响应详情",
                attachment_type=allure.attachment_type.JSON
            )
            
            return response
        except requests.exceptions.Timeout:
            log.error(f"请求超时: {full_url}")
            raise
        except requests.exceptions.ConnectionError:
            log.error(f"连接错误: {full_url}")
            raise
        except Exception as e:
            log.error(f"请求异常: {e}")
            raise
    
    def get(self, url: str, params: Dict = None, **kwargs) -> requests.Response:
        """
        发送GET请求
        
        Args:
            url: 请求URL
            params: URL参数
            **kwargs: 其他参数
            
        Returns:
            响应对象
        """
        return self._send_request('GET', url, params=params, **kwargs)
    
    def post(self, url: str, json: Dict = None, data: Any = None, **kwargs) -> requests.Response:
        """
        发送POST请求
        
        Args:
            url: 请求URL
            json: JSON格式的请求体
            data: 表单格式的请求体
            **kwargs: 其他参数
            
        Returns:
            响应对象
        """
        return self._send_request('POST', url, json=json, data=data, **kwargs)
    
    def put(self, url: str, json: Dict = None, data: Any = None, **kwargs) -> requests.Response:
        """
        发送PUT请求
        
        Args:
            url: 请求URL
            json: JSON格式的请求体
            data: 表单格式的请求体
            **kwargs: 其他参数
            
        Returns:
            响应对象
        """
        return self._send_request('PUT', url, json=json, data=data, **kwargs)
    
    def delete(self, url: str, **kwargs) -> requests.Response:
        """
        发送DELETE请求
        
        Args:
            url: 请求URL
            **kwargs: 其他参数
            
        Returns:
            响应对象
        """
        return self._send_request('DELETE', url, **kwargs)
    
    def patch(self, url: str, json: Dict = None, data: Any = None, **kwargs) -> requests.Response:
        """
        发送PATCH请求
        
        Args:
            url: 请求URL
            json: JSON格式的请求体
            data: 表单格式的请求体
            **kwargs: 其他参数
            
        Returns:
            响应对象
        """
        return self._send_request('PATCH', url, json=json, data=data, **kwargs)
    
    # ==================== Cookies 管理 ====================
    
    def set_cookies(self, cookies: Dict[str, str]):
        """
        设置 Cookies
        
        Args:
            cookies: Cookie 字典
        """
        self.session.cookies.update(cookies)
        log.debug(f"设置 Cookies: {list(cookies.keys())}")
    
    def get_cookies(self) -> Dict[str, str]:
        """
        获取当前 Cookies
        
        Returns:
            Cookie 字典
        """
        return dict(self.session.cookies)
    
    def clear_cookies(self):
        """清除所有 Cookies"""
        self.session.cookies.clear()
        log.debug("已清除所有 Cookies")
    
    def set_headers(self, headers: Dict[str, str]):
        """
        设置请求头
        
        Args:
            headers: 请求头字典
        """
        self.session.headers.update(headers)
        log.debug(f"更新请求头: {headers}")
    
    def set_auth(self, username: str, password: str):
        """
        设置基础认证
        
        Args:
            username: 用户名
            password: 密码
        """
        self.session.auth = (username, password)
        log.debug(f"设置认证: {username}")
    
    def set_token(self, token: str, token_type: str = "Bearer"):
        """
        设置Token认证
        
        Args:
            token: 认证Token
            token_type: Token类型，默认为 Bearer
            
        使用示例:
            client.set_token("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...")
            client.set_token("my-api-key", token_type="ApiKey")
        """
        self.session.headers.update({
            'Authorization': f'{token_type} {token}'
        })
        log.info(f"设置{token_type} Token认证")
    
    def set_bearer_token(self, token: str):
        """
        设置Bearer Token认证（快捷方法）
        
        Args:
            token: JWT或其他Bearer Token
        """
        self.set_token(token, "Bearer")
    
    def set_api_key(self, api_key: str, header_name: str = "X-API-Key"):
        """
        设置API Key认证
        
        Args:
            api_key: API密钥
            header_name: 请求头名称，默认为 X-API-Key
        """
        self.session.headers.update({
            header_name: api_key
        })
        log.info(f"设置API Key认证: {header_name}")
    
    def clear_auth(self):
        """
        清除所有认证信息
        """
        self.session.auth = None
        # 移除认证相关的请求头
        auth_headers = ['Authorization', 'X-API-Key', 'X-Auth-Token']
        for header in auth_headers:
            self.session.headers.pop(header, None)
        log.info("已清除所有认证信息")
    
    def close(self):
        """关闭会话"""
        self.session.close()
        log.debug("关闭HTTP会话")


# 使用示例
if __name__ == "__main__":
    # 创建客户端实例
    client = HttpClient()
    
    # GET请求示例
    response = client.get('/api/users', params={'page': 1, 'size': 10})
    print(f"状态码: {response.status_code}")
    
    # POST请求示例
    login_data = {
        'username': 'admin',
        'password': 'admin123'
    }
    response = client.post('/api/login', json=login_data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 关闭客户端
    client.close()
