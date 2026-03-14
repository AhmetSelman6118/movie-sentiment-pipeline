@echo off
setlocal

:: 1. 'sh' komutu sistem yolunda var mı diye bak
where sh >nul 2>nul
if %errorlevel% equ 0 (
    sh run_movie_analysis_pipeline.sh
    goto end
)

:: 2. Değilse, yaygın kurulum yollarında ara
if exist "C:\Program Files\Git\bin\sh.exe" (
    "C:\Program Files\Git\bin\sh.exe" run_movie_analysis_pipeline.sh
    goto end
)

if exist "%LocalAppData%\Programs\Git\bin\sh.exe" (
    "%LocalAppData%\Programs\Git\bin\sh.exe" run_movie_analysis_pipeline.sh
    goto end
)

:: 3. Hala bulunamadıysa uyarı ver
echo [HATA] Git Bash (sh.exe) bulunamadı. 
echo Lütfen kurulumun tamlandığından emin olun veya bilgisayarı yeniden başlatın.
pause

:end
if %errorlevel% neq 0 pause