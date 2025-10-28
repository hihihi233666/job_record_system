@echo off

echo 开始初始化Git仓库...

REM 检查Git是否安装
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo 错误: 未找到Git命令。请先安装Git。
    echo 下载地址: https://git-scm.com/downloads
    pause
    exit /b 1
)

REM 设置Git配置（请根据需要修改以下信息）
set GIT_USERNAME=job_record_system
set GIT_EMAIL=job_record_system@example.com

REM 初始化仓库
git init
if %errorlevel% neq 0 (
    echo 错误: Git初始化失败
    pause
    exit /b 1
)

echo Git仓库初始化成功！

REM 设置用户信息
git config user.name "%GIT_USERNAME%"
git config user.email "%GIT_EMAIL%"
echo Git用户信息设置成功！

REM 添加所有文件
git add .
if %errorlevel% neq 0 (
    echo 错误: 添加文件失败
    pause
    exit /b 1
)

echo 文件添加成功！

REM 提交初始版本
git commit -m "Initial commit"
if %errorlevel% neq 0 (
    echo 错误: 提交失败
    pause
    exit /b 1
)

echo 初始提交成功！

REM 提示用户设置远程仓库
echo. 
echo ==============================================
echo 本地仓库已准备就绪！
echo 要连接到GitHub仓库，请执行以下命令：
echo git remote add origin https://github.com/你的用户名/你的仓库名.git
echo git push -u origin master
echo ==============================================

echo. 
echo Git仓库初始化完成！
pause