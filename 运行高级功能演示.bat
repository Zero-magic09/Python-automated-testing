@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================
echo    AutoTestFramework 高级功能演示
echo    (展示企业级框架扩展能力)
echo ========================================
echo.

echo [信息] 正在清理旧数据...
if exist reports rmdir /s /q reports
if exist .pytest_cache rmdir /s /q .pytest_cache
mkdir reports

echo.
echo ========================================
echo [信息] 正在运行高级功能测试...
echo ========================================
call venv\Scripts\activate.bat

REM 运行高级功能测试，不计算覆盖率
pytest testcases/test_new_features.py --alluredir=reports/allure-results --no-cov -v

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
echo [完成] 高级功能演示完毕！
echo ========================================
echo.
echo  展示要点:
echo  - 点击"统计多次请求性能"查看性能指标JSON附件
echo  - 点击任意用例查看"请求详情"和"响应详情"
echo  - 展示 JSON Schema 验证、钩子机制、Token认证
echo.
call allure open reports/allure-report

pause
