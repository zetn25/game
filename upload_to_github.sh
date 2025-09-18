#!/bin/bash

# 🚀 快速上传到GitHub脚本
# 使用方法: ./upload_to_github.sh <github_username> <repository_name>

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_message() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_step() {
    echo -e "${BLUE}[STEP]${NC} $1"
}

# 检查参数
if [ $# -ne 2 ]; then
    print_error "使用方法: ./upload_to_github.sh <github_username> <repository_name>"
    print_error "示例: ./upload_to_github.sh myusername python-racing-game"
    exit 1
fi

USERNAME=$1
REPO_NAME=$2
REPO_URL="https://github.com/${USERNAME}/${REPO_NAME}.git"

print_message "🎮 准备上传Python赛车游戏到GitHub..."
print_message "目标仓库: ${REPO_URL}"

# 检查Git是否安装
if ! command -v git &> /dev/null; then
    print_error "Git未安装，请先安装Git: https://git-scm.com/"
    exit 1
fi

# 检查是否已经是Git仓库
if [ ! -d ".git" ]; then
    print_step "1. 初始化Git仓库..."
    git init
    print_message "✅ Git仓库已初始化"
else
    print_message "ℹ️  已存在Git仓库"
fi

# 检查Git配置
print_step "2. 检查Git配置..."
if ! git config user.name &> /dev/null || ! git config user.email &> /dev/null; then
    print_warning "需要配置Git用户信息"
    echo -n "请输入您的GitHub用户名: "
    read git_username
    echo -n "请输入您的邮箱地址: "
    read git_email
    
    git config --global user.name "$git_username"
    git config --global user.email "$git_email"
    print_message "✅ Git配置已更新"
fi

# 添加远程仓库
print_step "3. 设置远程仓库..."
if git remote get-url origin &> /dev/null; then
    print_warning "远程仓库已存在，正在更新..."
    git remote set-url origin "$REPO_URL"
else
    git remote add origin "$REPO_URL"
fi
print_message "✅ 远程仓库已设置: ${REPO_URL}"

# 添加文件
print_step "4. 添加项目文件..."
git add .
print_message "✅ 文件已添加到Git"

# 显示将要提交的文件
print_message "📄 将要提交的文件:"
git status --short

# 创建提交
print_step "5. 创建提交..."
COMMIT_MESSAGE="🎮 初始提交：完整的Python赛车游戏

✨ 功能特色:
- 完整的游戏机制（碰撞检测、道具系统、动态难度）
- 实时音效生成系统  
- 高质量视觉效果（粒子系统、发光效果）
- 响应式控制和物理模拟
- 跨平台兼容性

🎵 音效系统:
- 引擎声音、碰撞音效、得分音效、道具音效
- 实时波形合成，无需外部音频文件
- 音量控制和兼容性优化

🛠️ 技术亮点:
- 1200+行优化代码
- 虚拟分辨率系统
- 现代Python开发实践"

git commit -m "$COMMIT_MESSAGE"
print_message "✅ 提交已创建"

# 设置默认分支
print_step "6. 设置默认分支..."
git branch -M main
print_message "✅ 默认分支设置为main"

# 推送到GitHub
print_step "7. 推送到GitHub..."
print_warning "如果这是第一次推送，可能需要输入GitHub用户名和密码（或令牌）"
print_message "提示：如果需要认证，建议使用Personal Access Token代替密码"

if git push -u origin main; then
    print_message "🎉 成功！项目已上传到GitHub"
    print_message "🌐 仓库链接: https://github.com/${USERNAME}/${REPO_NAME}"
    print_message ""
    print_message "📝 下一步建议:"
    print_message "1. 访问GitHub仓库页面"
    print_message "2. 添加项目截图到README"
    print_message "3. 设置仓库topics: python, pygame, game, racing"
    print_message "4. 创建第一个Release版本"
    print_message ""
    print_message "🎮 享受分享您的游戏项目！"
else
    print_error "推送失败，请检查："
    print_error "1. 网络连接"
    print_error "2. GitHub仓库是否已创建"
    print_error "3. 认证信息是否正确"
    print_error "4. 查看详细错误信息并根据提示操作"
    exit 1
fi