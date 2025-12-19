@echo off
REM Lanceur ultra-rapide avec ouverture automatique
python main.py -q %1
if exist output\index.html (
    start output\index.html
)
