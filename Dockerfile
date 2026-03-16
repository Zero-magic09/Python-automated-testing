# AutoTestFramework Docker Image
# 基于 Python 3.12 官方镜像

FROM python:3.12-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    TEST_ENV=dev

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# 复制项目文件
COPY . .

# 创建日志和报告目录
RUN mkdir -p logs reports/allure-results reports/allure-report

# 默认命令：运行测试
CMD ["pytest", "--alluredir=reports/allure-results", "-v"]

# 构建镜像:
# docker build -t autotestframework .

# 运行测试:
# docker run --rm -v $(pwd)/reports:/app/reports autotestframework

# 运行特定测试:
# docker run --rm autotestframework pytest testcases/test_real_api.py -v
