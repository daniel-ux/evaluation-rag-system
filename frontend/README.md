# Text2SQL评估系统前端

基于Vue 3 + Webpack的现代化前端应用，提供Text2SQL评估的交互界面。

## 技术栈

- **Vue 3** - 渐进式JavaScript框架
- **Webpack 5** - 模块打包工具
- **Element Plus** - Vue 3 UI组件库
- **Axios** - HTTP客户端
- **Babel** - JavaScript编译器

## 项目结构

```
frontend/
├── public/
│   └── index.html          # HTML模板
├── src/
│   ├── App.vue            # 主应用组件
│   ├── main.js            # 应用入口
│   └── styles/
│       └── main.css       # 全局样式
├── package.json           # 项目配置
├── webpack.config.js      # Webpack配置
├── .babelrc              # Babel配置
├── .gitignore            # Git忽略文件
└── start.js              # 启动脚本
```

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 启动开发服务器

```bash
npm run serve
```

或者使用启动脚本：

```bash
node start.js
```

### 3. 构建生产版本

```bash
npm run build
```

## 可用脚本

- `npm run serve` - 启动开发服务器
- `npm run build` - 构建生产版本
- `npm run dev` - 启动开发服务器并自动打开浏览器
- `npm run lint` - 代码检查

## 开发服务器

开发服务器运行在 `http://localhost:8080`，具有以下特性：

- **热重载** - 代码修改后自动刷新
- **代理配置** - API请求自动代理到后端服务
- **Source Map** - 便于调试
- **自动打开浏览器** - 启动后自动打开

## API代理

前端开发服务器配置了API代理，所有 `/api/*` 请求会自动转发到后端服务 `http://localhost:5000`。

## 环境要求

- Node.js 14+
- npm 6+

## 浏览器支持

- Chrome 60+
- Firefox 60+
- Safari 12+
- Edge 79+

## 开发说明

### 组件结构

- `App.vue` - 主应用组件，包含所有功能模块
- 使用Vue 3 Composition API
- 集成Element Plus组件库
- 响应式设计，支持移动端

### 样式系统

- 使用CSS模块化
- 响应式设计
- Element Plus主题定制
- 渐变背景和卡片设计

### 状态管理

- 使用Vue 3响应式API
- 本地状态管理
- 异步数据获取

## 部署

### 构建生产版本

```bash
npm run build
```

构建文件将输出到 `dist/` 目录。

### 部署到服务器

将 `dist/` 目录内容上传到Web服务器即可。

## 故障排除

### 常见问题

1. **端口被占用**
   ```bash
   # 修改webpack.config.js中的port配置
   port: 8081
   ```

2. **API请求失败**
   - 确保后端服务已启动
   - 检查代理配置

3. **依赖安装失败**
   ```bash
   # 清除缓存重新安装
   npm cache clean --force
   rm -rf node_modules package-lock.json
   npm install
   ```

4. **构建失败**
   - 检查Node.js版本
   - 确保所有依赖已安装

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 许可证

MIT License
