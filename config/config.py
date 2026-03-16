"""
配置管理模块
支持多环境配置切换(dev/test/prod)
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any


class Config:
    """配置管理类"""
    
    def __init__(self, env: str = "dev"):
        """
        初始化配置
        
        Args:
            env: 环境名称，可选值: dev, test, prod
        """
        self.env = env
        self.config_dir = Path(__file__).parent
        self.config_file = self.config_dir / f"{env}.yaml"
        self.config_data = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """
        加载配置文件
        
        Returns:
            配置字典
        """
        if not self.config_file.exists():
            raise FileNotFoundError(f"配置文件不存在: {self.config_file}")
        
        with open(self.config_file, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        
        return config
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置项(支持嵌套key，用.分隔)
        
        Args:
            key: 配置键，支持嵌套如 'request.timeout'
            default: 默认值
            
        Returns:
            配置值
        """
        keys = key.split('.')
        value = self.config_data
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    @property
    def base_url(self) -> str:
        """获取基础URL"""
        return self.get('base_url', '')
    
    @property
    def timeout(self) -> int:
        """获取请求超时时间"""
        return self.get('request.timeout', 30)
    
    @property
    def retry(self) -> int:
        """获取重试次数"""
        return self.get('request.retry', 3)


# 创建全局配置实例
# 可以通过环境变量 TEST_ENV 指定环境
env = os.getenv('TEST_ENV', 'dev')
config = Config(env)


# 使用示例
if __name__ == "__main__":
    print(f"当前环境: {config.env}")
    print(f"基础URL: {config.base_url}")
    print(f"超时时间: {config.timeout}")
    print(f"重试次数: {config.retry}")
    print(f"日志级别: {config.get('log.level')}")
