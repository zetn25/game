#!/bin/bash
# 简易赛车游戏启动脚本

echo "启动简易赛车游戏..."
echo "========================"

# 检查虚拟环境是否存在
if [ ! -d ".venv" ]; then
    echo "创建Python虚拟环境..."
    python3 -m venv .venv
    echo "激活虚拟环境并安装依赖..."
    .venv/bin/pip install pygame
fi

# 运行游戏
echo "正在启动游戏..."
.venv/bin/python test.py

echo "游戏已退出，感谢游玩！"