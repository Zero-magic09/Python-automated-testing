"""
日志工具模块
使用 loguru 实现统一的日志管理
支持控制台输出和文件记录
"""

import os
import sys
from loguru import logger
from pathlib import Path

# 获取项目根目录
PROJECT_ROOT = Path(__file__).parent.parent
LOG_DIR = PROJECT_ROOT / "logs"

# 确保日志目录存在
LOG_DIR.mkdir(exist_ok=True)


class Logger:
    """日志管理类"""
    
    def __init__(self):
        """初始化日志配置"""
        # 移除默认的 handler
        logger.remove()
        
        # 添加控制台输出 handler
        logger.add(
            sys.stdout,
            format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
                   "<level>{level: <8}</level> | "
                   "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
                   "<level>{message}</level>",
            level="DEBUG",
            colorize=True
        )
        
        # 添加文件输出 handler - 所有日志
        logger.add(
            LOG_DIR / "test_{time:YYYY-MM-DD}.log",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
            level="DEBUG",
            rotation="00:00",  # 每天0点轮转
            retention="30 days",  # 保留30天
            encoding="utf-8"
        )
        
        # 添加错误日志文件 handler
        logger.add(
            LOG_DIR / "error_{time:YYYY-MM-DD}.log",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
            level="ERROR",
            rotation="00:00",
            retention="30 days",
            encoding="utf-8"
        )
        
        self.logger = logger
    
    def get_logger(self):
        """获取logger实例"""
        return self.logger


# 创建全局logger实例
log_instance = Logger()
log = log_instance.get_logger()


# 使用示例
if __name__ == "__main__":
    log.debug("这是一条调试日志")
    log.info("这是一条信息日志")
    log.warning("这是一条警告日志")
    log.error("这是一条错误日志")
    log.success("这是一条成功日志")
