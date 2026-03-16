@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================
echo    AutoTestFramework 自动化测试
echo ========================================
echo.

echo [信息] 正在清理旧数据...
if exist reports rmdir /s /q reports
if exist .pytest_cache rmdir /s /q .pytest_cache
if exist .coverage del /f .coverage
mkdir reports

echo.
echo ========================================
echo [信息] 正在运行测试...
echo ========================================
call venv\Scripts\activate.bat

REM 运行测试 (排除失败演示用例)
REM pytest.ini 已配置 allure 和 coverage 选项
pytest --ignore=testcases/test_demo_failures.py -v
if errorlevel 1 (
    echo [警告] 部分测试未通过，但继续生成报告...
)

echo.
echo ========================================
echo [信息] 正在生成 Allure 报告...
echo ========================================
call allure generate reports/allure-results -o reports/allure-report --clean
if errorlevel 1 (
    echo [错误] Allure 报告生成失败！
    pause
    exit /b 1
)

echo.
echo ========================================
echo [完成] 测试执行完毕！
echo ========================================
echo.
echo  - Allure 报告: 即将自动打开
echo  - 覆盖率报告: reports\coverage\index.html
echo.
call allure open reports/allure-report

pause
