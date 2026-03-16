# AutoTestFramework - 基于Python的自动化测试框架

[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/)
[![Requests](https://img.shields.io/badge/Requests-2.31.0-orange.svg)](https://requests.readthedocs.io/)
[![Pytest](https://img.shields.io/badge/Pytest-7.4.3-brightgreen.svg)](https://docs.pytest.org/)
[![Allure](https://img.shields.io/badge/Allure-2.13.2-blueviolet.svg)](https://docs.qameta.io/allure/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

一个高效、稳定、易扩展的企业级接口自动化测试框架，旨在解决毕业设计中的接口测试需求。

## 📋 项目简介

**AutoTestFramework** 是一个全功能的 API 自动化测试解决方案，专为现代 Web 服务设计。它基于分层设计的思想，将请求封装、断言逻辑、测试数据和配置管理深度分离，提供了极佳的可维护性和扩展性。

### ✨ 核心特性

- 🛠️ **多方法支持**: 完美支持 GET, POST, PUT, DELETE, PATCH 等标准 HTTP 方法。
- ⚖️ **深度断言**: 内置 10+ 种断言方法，支持 JSONPath 提取和 JSON Schema 结构验证。
- 🔑 **认证体系**: 集成 Bearer Token 和 API Key 认证机制。
- 🪝 **强大钩子**: 提供请求前置和响应后置钩子，方便集成统一日志、监控或参数签名。
- 📊 **性能统计**: 自动记录并统计请求耗时、状态码分布等关键性能指标。
- 🌍 **多环境适配**: 通过简单的配置切换无缝运行在开发、测试或生产环境。
- 📂 **数据驱动**: 基于 YAML 的数据驱动模式，实现测试用例与代码的完全解耦。
- 🐳 **容器化支持**: 完美适配 Docker 和 CI/CD 流水线。

## 🛠️ 技术栈

| 组件 | 说明 |
| :--- | :--- |
| **Python 3.12+** | 核心开发语言，利用现代异步和类型提示特性 |
| **Requests** | 工业级 HTTP 客户端库 |
| **Pytest** | 强大的测试执行引擎与 Fixture 系统 |
| **Allure** | 极致美观的交互式测试报告系统 |
| **PyYAML** | 灵活的配置文件与测试数据处理器 |
| **Loguru** | 现代化、结构化的日志记录工具 |
| **JSONSchema** | 严格的响应结构自动验证工具 |

## 📁 项目结构

```text
AutoTestFramework/
├── config/                  # 环境配置管理 (Yaml + Python)
├── core/                    # 核心模块 (HttpClient, Assertions)
├── utils/                   # 工具类 (Logger, YamlHandler)
├── data/                    # 测试数据 (YAML 驱动)
├── testcases/               # 测试脚本 (基于 Pytest)
├── docs/                    # 详尽的项目手册
├── reports/                 # 自动生成的测试报告与覆盖率
├── logs/                    # 运行日志归档
├── requirements.txt        # 项目依赖清单
├── Dockerfile              # 容器化部署配置
└── 运行测试.bat            # Windows 一键执行入口
```

## 🚀 快速上手

### 1. 环境安装

推荐使用虚拟环境以保持系统纯净：

```bash
# 创建并激活虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 安装项目依赖
pip install -r requirements.txt
```

### 2. 运行测试

支持多种运行方式，满足不同场景需求：

- **基础运行**: `pytest`
- **生成 Allure 报告**: 
  ```bash
  pytest --alluredir=reports/allure-results
  allure serve reports/allure-results
  ```
- **Windows 用户**: 直接双击 `运行测试.bat` 即可一键运行并查看报告。

## 📚 详细文档

为了帮助您更好地理解和使用本项目，我们在 `docs/` 目录下提供了详细的指南：

- 🛠️ [使用指南](docs/使用指南.md) - 深入了解框架各项功能。
- 🎓 [答辩演示指南](docs/答辩演示指南.md) - 针对毕业设计的演示方案。
- 🏗️ [项目简介](docs/项目简介.md) - 框架设计理念与技术细节。
- 🚚 [项目迁移指南](docs/项目迁移指南.md) - 如何在不同机器上部署。

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

---
**Happy Testing!** 如果本项目对你有帮助，欢迎点个 ⭐ **Star** 支持一下！
