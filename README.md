# 学术翻译系统

一个基于微服务架构的PDF学术文档翻译系统，支持将PDF文档翻译为Markdown格式，同时保留公式和图片结构。

## 系统特性

- 🔄 **微服务架构**: 模块化设计，易于维护和扩展
- 📄 **PDF解析**: 完整保留PDF文档的格式和结构
- 🖼️ **图片翻译**: 支持文档中图片的翻译
- 🧮 **公式保留**: 完美保留数学公式和符号
- 📚 **术语管理**: 专业术语提取和校准
- 🌐 **多语言支持**: 基于先进的大语言模型
- 🎨 **现代界面**: 基于Next.js的响应式用户界面

## 系统架构

```
┌─────────────────┐    ┌─────────────────┐
│   前端界面      │    │   协调器服务    │
│   (Next.js)     │◄──►│   (FastAPI)     │
│   端口: 3000    │    │   端口: 8000    │
└─────────────────┘    └─────────────────┘
                                │
                ┌───────────────┼───────────────┐
                │               │               │
        ┌───────▼──────┐ ┌──────▼──────┐ ┌─────▼──────┐
        │ 文本翻译服务  │ │图片翻译服务 │ │ 术语服务   │
        │ (FastAPI)    │ │ (FastAPI)   │ │ (FastAPI)  │
        │ 端口: 8001   │ │ 端口: 8002  │ │ 端口: 8003 │
        └──────────────┘ └─────────────┘ └────────────┘
                                │
                        ┌───────▼──────┐
                        │ PDF翻译服务  │
                        │ (FastAPI)    │
                        │ 端口: 8004   │
                        └──────────────┘
```

## 快速开始

### 环境要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 一键启动

#### Windows

```bash
# 快速启动（包含依赖安装）
quick_start.bat

# 或仅启动服务（假设依赖已安装）
start_all.bat
```

#### Linux/Mac

```bash
# 快速启动（包含依赖安装）
chmod +x quick_start.sh
./quick_start.sh

# 或仅启动服务（假设依赖已安装）
chmod +x start_all.sh
./start_all.sh
```

### 手动启动

详细的手动启动步骤请参考 [启动指南](./STARTUP_GUIDE.md)

## 访问地址

- **前端界面**: http://localhost:3000
- **API文档**: http://localhost:8000/docs

## 配置说明

在项目根目录创建 `.env` 文件并配置以下环境变量：

```env
DASHSCOPE_API_KEY=your_dashscope_api_key_here
```

## 停止服务

#### Windows

```bash
stop_all.bat
```

#### Linux/Mac

```bash
./stop_all.sh
```

## 项目结构

```
academic-translator/
├── frontend/                    # 前端应用
│   ├── app/                    # Next.js应用目录
│   ├── public/                 # 静态资源
│   └── package.json            # 前端依赖配置
├── services/                    # 后端微服务
│   ├── coordinator/            # 协调器服务
│   ├── text_translation_service/ # 文本翻译服务
│   ├── image_translation_service/ # 图片翻译服务
│   ├── term_service/           # 术语服务
│   ├── pdf_translation_service/ # PDF翻译服务
│   └── shared/                 # 共享模块
│       └── ports.py            # 端口配置
├── start_all.bat               # Windows启动脚本
├── start_all.sh                # Linux/Mac启动脚本
├── quick_start.bat             # Windows快速启动脚本
├── quick_start.sh              # Linux/Mac快速启动脚本
├── stop_all.bat                # Windows停止脚本
├── stop_all.sh                 # Linux/Mac停止脚本
└── STARTUP_GUIDE.md            # 详细启动指南
```

## 技术栈

- **前端**: Next.js, React, TypeScript, Tailwind CSS
- **后端**: FastAPI, Python, Pydantic
- **PDF处理**: PyMuPDF
- **翻译引擎**: 阿里云百炼, 百度翻译
- **图像处理**: OpenCV, PIL

## 开发指南

### 添加新的微服务

1. 在 `services/` 目录下创建新的服务目录
2. 在 `services/shared/ports.py` 中添加新服务的端口配置
3. 更新启动脚本以包含新服务

### 修改端口配置

所有端口配置集中在 `services/shared/ports.py` 文件中，修改此文件即可调整各服务的端口。

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。

## 联系方式

如有问题，请通过Issue联系我们。