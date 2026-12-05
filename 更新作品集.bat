@echo off
cd /d "%~dp0"
title 更新作品集
echo ==========================================
echo   703霖 作品集 - 更新作品清单
echo ==========================================
echo.
echo 正在扫描 media 文件夹里的照片和视频...
echo.
set PYTHONIOENCODING=gbk:replace
python scan.py
echo.
echo 完成。双击 index.html 即可在浏览器预览。
echo.
pause
