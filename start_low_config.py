#!/usr/bin/env python3
"""
Text2SQL评估系统低配置版本启动脚本
专为低配置机器优化，无需GPU，最小内存占用
"""
import os
import sys
import subprocess

def check_requirements():
    """检查基础依赖是否安装"""
    try:
        import flask
        import numpy
        import sqlparse
        print("✓ 基础依赖已安装")
        return True
    except ImportError as e:
        print(f"✗ 缺少依赖: {e}")
        return False

def install_requirements():
    """安装基础依赖"""
    print("正在安装基础依赖...")
    try:
        # 只安装最基础的依赖
        basic_deps = [
            "flask==2.3.3",
            "flask-cors==4.0.0", 
            "python-dotenv==1.0.0",
            # numpy: 3.13 使用 2.x，老版本使用 1.24
            ("numpy>=2.1.0,<3" if sys.version_info >= (3,13) else "numpy==1.24.3"),
            "sqlparse==0.4.4"
        ]
        
        for dep in basic_deps:
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
        
        print("✓ 基础依赖安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ 依赖安装失败: {e}")
        return False

def check_env_file():
    """检查环境变量文件"""
    env_file = "backend/.env"
    if not os.path.exists(env_file):
        print("⚠ 未找到 .env 文件，创建默认配置...")
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write("# 低配置优化配置\n")
            f.write("HF_ENDPOINT=https://hf-mirror.com\n")
            f.write("FLASK_ENV=development\n")
            f.write("FLASK_DEBUG=True\n")
            f.write("OPTIMIZATION=low_config\n")
        print("✓ 已创建默认 .env 文件")
    return True

def main():
    """主函数"""
    print("=== Text2SQL评估系统低配置版本启动 ===")
    print("⚡ 专为低配置机器优化")
    print("💾 最小内存占用，无需GPU")
    print("🤗 使用HuggingFace镜像: https://hf-mirror.com")
    print("🔧 基于规则评估，无需大模型")
    
    # 检查依赖
    if not check_requirements():
        print("正在安装基础依赖...")
        if not install_requirements():
            print("依赖安装失败，请手动安装")
            return
    
    # 检查环境变量
    if not check_env_file():
        print("请先配置环境变量文件")
        return
    
    # 启动Flask应用
    print("启动低配置后端服务...")
    print("📊 访问地址: http://localhost:5000")
    print("🔍 健康检查: http://localhost:5000/api/health")
    print("📋 测试数据: http://localhost:5000/api/test-data")
    print("⏹️  按 Ctrl+C 停止服务")
    print("-" * 50)
    
    os.chdir("backend")
    try:
        subprocess.run([sys.executable, "app_low_config.py"])
    except KeyboardInterrupt:
        print("\n服务已停止")
    except Exception as e:
        print(f"启动失败: {e}")

if __name__ == "__main__":
    main()
