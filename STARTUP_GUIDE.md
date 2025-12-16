# 学术翻译系统启动指南

## 系统概述

学术翻译系统是一个基于微服务架构的PDF文档翻译平台，支持将学术PDF文档翻译为Markdown格式，同时保留公式和图片结构。

## 系统架构

系统由以下微服务组成：

1. **协调器服务** (端口: 8000) - 负责协调各个翻译服务
2. **文本翻译服务** (端口: 8001) - 提供文本翻译功能
3. **图片翻译服务** (端口: 8002) - 提供图片翻译功能
4. **术语服务** (端口: 8003) - 提供术语提取和校准功能
5. **PDF翻译服务** (端口: 8004) - 提供PDF解析和翻译功能
6. **前端服务** (端口: 3000) - 基于Next.js的用户界面

## 启动前准备

### 1. 安装Python依赖

每个微服务都需要安装Python依赖，请在各服务目录下执行：

```bash
# 协调器服务
cd services/coordinator
pip install -r requirements.txt

# 文本翻译服务
cd services/text_translation_service
pip install -r requirements.txt

# 图片翻译服务
cd services/image_translation_service
pip install -r requirements.txt

# 术语服务
cd services/term_service
pip install -r requirements.txt

# PDF翻译服务
cd services/pdf_translation_service
pip install -r requirements.txt
```

### 2. 安装前端依赖

```bash
cd frontend
npm install
```

### 3. 配置环境变量

创建 `.env` 文件并配置必要的环境变量：

```bash
# 在项目根目录创建 .env 文件
DASHSCOPE_API_KEY=your_dashscope_api_key_here
```

## 启动方式

### 方式一：使用启动脚本（推荐）

#### Windows系统

双击运行 `start_all.bat` 文件，或在命令行中执行：

```bash
start_all.bat
```

#### Linux/Mac系统

在终端中执行：

```bash
chmod +x start_all.sh
./start_all.sh
```

### 方式二：手动启动各个服务

#### 1. 启动协调器服务

```bash
cd services/coordinator
python main.py
```

#### 2. 启动文本翻译服务

```bash
cd services/text_translation_service
python -m app.main
```

#### 3. 启动图片翻译服务

```bash
cd services/image_translation_service
python -m app.main
```

#### 4. 启动术语服务

```bash
cd services/term_service
python -m app.main
```

#### 5. 启动PDF翻译服务

```bash
cd services/pdf_translation_service
python -m app.main
```

#### 6. 启动前端服务

```bash
cd frontend
npm run dev
```

## 访问地址

启动成功后，可以通过以下地址访问：

- **前端界面**: http://localhost:3000
- **协调器API文档**: http://localhost:8000/docs
- **文本翻译API文档**: http://localhost:8001/docs
- **图片翻译API文档**: http://localhost:8002/docs
- **术语API文档**: http://localhost:8003/docs
- **PDF翻译API文档**: http://localhost:8004/docs

## 停止服务

### 使用停止脚本

#### Windows系统

双击运行 `stop_all.bat` 文件，或在命令行中执行：

```bash
stop_all.bat
```

#### Linux/Mac系统

在终端中执行：

```bash
chmod +x stop_all.sh
./stop_all.sh
```

### 手动停止

在各个服务的终端窗口中按 `Ctrl+C` 停止服务。

## 常见问题

### 1. 端口冲突

如果遇到端口冲突，请检查是否有其他程序占用了以下端口：
- 8000 (协调器服务)
- 8001 (文本翻译服务)
- 8002 (图片翻译服务)
- 8003 (术语服务)
- 8004 (PDF翻译服务)
- 3000 (前端服务)

可以使用以下命令查看端口占用情况：

#### Windows

```bash
netstat -ano | findstr :8000
```

#### Linux/Mac

```bash
lsof -i :8000
```

### 2. 依赖安装失败

如果遇到Python依赖安装失败，可以尝试：

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. 前端启动失败

如果前端启动失败，请确保Node.js版本符合要求，并尝试：

```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### 4. API密钥配置

确保在环境变量中正确配置了 `DASHSCOPE_API_KEY`，否则文本翻译服务可能无法正常工作。

## 开发模式

在开发模式下，各服务会启用热重载功能，修改代码后会自动重启服务。

## 生产部署

在生产环境中，建议使用Docker容器化部署，并配置反向代理和负载均衡。