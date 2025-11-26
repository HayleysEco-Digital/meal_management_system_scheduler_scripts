@echo off

:: Set your shutdown logs folder
set "logpath=C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\ShutDownLogs"

:: Create folder if missing
if not exist "%logpath%" mkdir "%logpath%"

:: Build timestamp-based filename
set "timestamp=%date:~-4%%date:~4,2%%date:~7,2%_%time:~0,2%%time:~3,2%%time:~6,2%"
set "timestamp=%timestamp: =0%"  :: remove spaces in hour field

:: New file created at every shutdown
set "filepath=%logpath%\shutdown_%timestamp%.txt"

echo Shutdown executed on %date% %time% > "%filepath%"
