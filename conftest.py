"""
Pytest配置文件 - conftest.py
定义全局的fixture和钩子函数
"""

import sys
from pathlib import Path

# 将项目根目录添加到Python路径，确保模块可以被正确导入
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

import pytest
import allure
import os
import platform
from datetime import datetime
from config.config import config
from core.http_client import HttpClient
from core.assertions import Assertions
from utils.logger import log


@pytest.fixture(scope='session')
def http_client():
    """
    Session级别的HTTP客户端fixture (全局)
    
    整个测试会话只创建一次，适用于不继承 BaseTestCase 的测试
    注意: 继承 BaseTestCase 的测试类应使用 client fixture (class级别)
    """
    client = HttpClient()
    log.info("创建Session级HTTP客户端")
    yield client
    client.close()
    log.info("关闭Session级HTTP客户端")


@pytest.fixture(scope='function')
def assertions():
    """
    Function级别的断言fixture (全局)
    
    每个测试函数都会创建新的实例
    注意: 继承 BaseTestCase 的测试类会使用 class 级别的 assertions
    """
    return Assertions()


@pytest.fixture(scope='session', autouse=True)
def test_session_setup():
    """
    Session级别的setup/teardown
    在所有测试开始前和结束后执行
    """
    start_time = datetime.now()
    log.info("=" * 80)
    log.info(f"测试会话开始: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    log.info("=" * 80)
    
    yield
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    log.info("=" * 80)
    log.info(f"测试会话结束: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    log.info(f"总耗时: {duration:.2f} 秒")
    log.info("=" * 80)


# Pytest钩子函数 - 用于Allure报告增强

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    收集测试结果，用于失败时截图或记录
    """
    outcome = yield
    report = outcome.get_result()
    
    # 为Allure报告添加额外信息
    if report.when == 'call':
        if report.failed:
            # 测试失败时的处理
            log.error(f"测试失败: {item.name}")
            # 这里可以添加截图等操作
        elif report.passed:
            log.success(f"测试通过: {item.name}")


def pytest_collection_modifyitems(items):
    """
    修改测试用例集合
    用于添加中文测试名称到Allure报告
    """
    for item in items:
        # 添加用例描述到Allure
        if item.obj.__doc__:
            allure.dynamic.description(item.obj.__doc__)
        
        # 为测试添加标签
        if 'login' in item.nodeid:
            allure.dynamic.tag('登录模块')
        elif 'user' in item.nodeid:
            allure.dynamic.tag('用户模块')


@pytest.fixture(scope='function', autouse=True)
def test_case_log(request):
    """
    自动记录每个测试用例的开始和结束
    """
    test_name = request.node.name
    log.info(f"开始执行测试: {test_name}")
    
    yield
    
    log.info(f"完成执行测试: {test_name}")


def pytest_sessionfinish(session, exitstatus):
    """
    测试会话结束时，收集环境信息并写入环境文件
    """
    # 尝试获取alluredir参数
    try:
        report_dir = session.config.option.allure_report_dir
    except AttributeError:
        report_dir = None
        
    if not report_dir:
        report_dir = "reports/allure-results"
        
    report_path = Path(report_dir)
    if not report_path.exists():
        try:
            report_path.mkdir(parents=True)
        except Exception:
            pass
    
    env_info = {
        "Base URL": config.base_url,
        "Platform": platform.system() + " " + platform.release(),
        "Python Version": platform.python_version(),
        "Author": "AutoTestFramework",
        "Environment": config.env
    }
    
    env_file = report_path / "environment.properties"
    try:
        with open(env_file, "w", encoding="utf-8") as f:
            for key, value in env_info.items():
                f.write(f"{key}={value}\n")
        log.info(f"已生成环境信息文件: {env_file}")
    except Exception as e:
        log.error(f"生成环境信息文件失败: {e}")
    
    # Copy categories.json for Chinese category names
    import shutil
    categories_src = Path(__file__).parent / "categories.json"
    if categories_src.exists():
        try:
            shutil.copy(categories_src, report_path / "categories.json")
            log.info(f"已复制分类配置文件")
        except Exception as e:
            log.error(f"复制分类配置文件失败: {e}")
