@ECHO off
REM run.bat template

IF "(env) " neq "%PROMPT:~0,6%" ECHO Please run setup.bat first && EXIT /b

python application.py %*

ECHO.Done
