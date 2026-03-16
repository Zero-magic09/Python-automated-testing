# PyCharm 中文版安装项目依赖指南

## 📖 方法一：使用图形界面安装（最简单，推荐）

### 步骤1：在 PyCharm 中打开项目

1. 打开 **PyCharm**
2. 点击 **文件** → **打开**（或 `Ctrl + O`）
3. 选择项目目录：
   ```
   d:\python\基于Python的自动化测试框架的设计与实现\AutoTestFramework
   ```
4. 点击 **确定**

---

### 步骤2：配置 Python 解释器

1. 点击 **文件** → **设置**（或按 `Ctrl + Alt + S`）
2. 在左侧菜单中选择：**项目: AutoTestFramework** → **Python 解释器**
3. 点击右上角的 **⚙️ 齿轮图标** → **添加** → **添加本地解释器**
4. 选择 **现有环境**
5. 点击 **...** 浏览按钮，找到虚拟环境的Python：
   ```
   d:\python\基于Python的自动化测试框架的设计与实现\AutoTestFramework\venv\Scripts\python.exe
   ```
6. 点击 **确定** 确认

> ✅ 此时 PyCharm 会自动激活虚拟环境

---

### 步骤3：安装依赖包

#### ⭐ 推荐方法：通过 requirements.txt 一键安装

1. 在 PyCharm 左侧**项目**窗口中，找到 `requirements.txt` 文件
2. 双击打开该文件
3. PyCharm 会在文件顶部显示**黄色提示条**
4. 点击黄色提示条中的 **安装要求** 按钮
5. 点击 **安装** 按钮
6. 等待安装完成

✅ 完成！所有依赖包都安装好了！

---

## 📖 方法二：使用终端安装

### 步骤1：打开终端

1. 在 PyCharm 底部找到 **终端** 标签
2. 如果没有看到，点击菜单 **查看** → **工具窗口** → **终端**

### 步骤2：激活虚拟环境并安装

```bash
venv\Scripts\activate
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

## 📦 项目依赖包清单

| 包名 | 版本 | 用途 |
|------|------|------|
| requests | 2.31.0 | HTTP 请求库 |
| pytest | 7.4.3 | 测试框架 |
| pytest-cov | - | 代码覆盖率 |
| allure-pytest | 2.13.2 | Allure 可视化报告 |
| PyYAML | 6.0.1 | YAML 配置文件 |
| jsonpath | 0.82 | JSON 数据提取 |
| loguru | 0.7.2 | 日志工具 |
| jsonschema | 4.20.0 | JSON Schema 验证 |

---

## 🚀 运行测试

安装完成后，可以直接双击以下脚本运行测试：

| 脚本 | 功能 |
|------|------|
| `运行测试.bat` | 运行全部测试 + 生成 Allure 报告 |
| `运行失败演示.bat` | 答辩演示用 |
| `运行高级功能演示.bat` | 高级功能演示 |

---

## ❓ 常见问题

**Q: 没有显示黄色提示条？**
A: 使用终端方式安装。

**Q: 安装速度慢？**
A: 使用清华镜像：`pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`

**Q: 提示找不到虚拟环境？**
A: 在终端执行 `python -m venv venv` 创建虚拟环境。
