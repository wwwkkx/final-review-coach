@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul && (py -3 serve.py %* & goto end)
where python >nul 2>nul && (python serve.py %* & goto end)
echo 没有找到 Python。请先到 https://www.python.org/downloads/ 安装，安装时勾选 Add python.exe to PATH。
echo 不接入模型的话，直接双击 index.html 就能用。
:end
pause
