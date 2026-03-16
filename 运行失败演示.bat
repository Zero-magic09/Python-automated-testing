@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================
echo    AutoTestFramework 失败演示
echo    (用于答辩展示错误追踪能力)
echo ========================================
echo.

echo [信息] 正在清理旧数据...
if exist reports rmdir /s /q reports
if exist .pytest_cache rmdir /s /q .pytest_cache
mkdir reports

echo.
echo ========================================
echo [信息] 正在运行失败演示测试...
echo ========================================
call venv\Scripts\activate.bat

REM 仅运行失败演示测试，不计算覆盖率
pytest testcases/test_demo_failures.py --alluredir=reports/allure-results --no-cov -v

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
echo [完成] 失败演示执行完毕！
echo ========================================
echo.
echo  预期结果: 7 失败 / 1 成功
echo  展示要点: 点击失败用例查看详细错误信息
echo.
call allure open reports/allure-report

pause
