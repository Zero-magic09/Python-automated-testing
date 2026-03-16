"""
YAML文件处理工具
用于读取测试用例数据
"""

import yaml
from pathlib import Path
from typing import Dict, List, Any
from utils.logger import log


class YamlHandler:
    """YAML文件处理类"""
    
    def __init__(self, file_path: str = None):
        """
        初始化
        
        Args:
            file_path: YAML文件路径
        """
        self.file_path = None
        if file_path:
            self.file_path = Path(file_path)
    
    def read_yaml(self, file_path: str = None) -> Dict[str, Any]:
        """
        读取YAML文件
        
        Args:
            file_path: YAML文件路径(可选)
            
        Returns:
            YAML数据字典
        """
        if file_path:
            self.file_path = Path(file_path)
        
        if not self.file_path or not self.file_path.exists():
            log.error(f"YAML文件不存在: {self.file_path}")
            return {}
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            log.debug(f"成功读取YAML文件: {self.file_path}")
            return data or {}
        except Exception as e:
            log.error(f"读取YAML文件失败: {e}")
            return {}
    
    def write_yaml(self, data: Dict[str, Any], file_path: str = None) -> bool:
        """
        写入YAML文件
        
        Args:
            data: 要写入的数据
            file_path: YAML文件路径(可选)
            
        Returns:
            是否成功
        """
        if file_path:
            self.file_path = Path(file_path)
        
        if not self.file_path:
            log.error("未指定YAML文件路径")
            return False
        
        try:
            # 确保目录存在
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(self.file_path, 'w', encoding='utf-8') as f:
                yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
            log.debug(f"成功写入YAML文件: {self.file_path}")
            return True
        except Exception as e:
            log.error(f"写入YAML文件失败: {e}")
            return False
    
    def get_test_cases(self, case_name: str = None) -> List[Dict[str, Any]]:
        """
        获取测试用例数据
        
        Args:
            case_name: 测试用例名称(可选)，不传则返回所有用例
            
        Returns:
            测试用例列表
        """
        data = self.read_yaml()
        
        if not data:
            return []
        
        if case_name:
            # 返回指定用例
            case_data = data.get(case_name, [])
            if isinstance(case_data, list):
                return case_data
            else:
                return [case_data]
        else:
            # 返回所有用例
            all_cases = []
            for cases in data.values():
                if isinstance(cases, list):
                    all_cases.extend(cases)
                else:
                    all_cases.append(cases)
            return all_cases


# 使用示例
if __name__ == "__main__":
    # 创建示例数据
    test_data = {
        "login_test": [
            {
                "case_name": "登录成功",
                "url": "/api/login",
                "method": "POST",
                "data": {
                    "username": "admin",
                    "password": "admin123"
                },
                "expected": {
                    "status_code": 200,
                    "msg": "登录成功"
                }
            },
            {
                "case_name": "密码错误",
                "url": "/api/login",
                "method": "POST",
                "data": {
                    "username": "admin",
                    "password": "wrong"
                },
                "expected": {
                    "status_code": 401,
                    "msg": "密码错误"
                }
            }
        ]
    }
    
    # 写入示例文件
    handler = YamlHandler()
    handler.write_yaml(test_data, "../data/example.yaml")
    
    # 读取示例
    handler = YamlHandler("../data/example.yaml")
    cases = handler.get_test_cases("login_test")
    print(f"读取到 {len(cases)} 个测试用例")
