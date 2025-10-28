@echo off

REM IT岗位求职记录系统启动脚本
REM 作者：梁子强
REM 学号：20234024

echo ===================================
echo         IT岗位求职记录系统
 echo          启动程序
 echo ===================================

REM 检查Python是否安装
python --version > nul 2> nul
if %errorlevel% neq 0 (
    echo 错误：未找到Python环境，请先安装Python 3.x版本！
    pause
    exit /b 1
)

echo 正在安装所需依赖包...
python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if %errorlevel% neq 0 (
    echo 警告：依赖包安装失败，程序可能无法正常运行！
    pause
)

echo 正在启动IT岗位求职记录系统...
python main.py

pause