@echo off
setlocal

:: ---------- CONFIG ----------
set LOGFILE="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\task_log.txt"
set HTMLFILE="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\task_log.html"

set PYTHON_EXE="C:\Users\Sanjey.Asirvatham\AppData\Local\Programs\Python\Python311\pythonw.exe"
set SCRIPT4="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\backup_meal_allocations.py"

:: ---------- Create HTML file if it does not exist ----------
if not exist %HTMLFILE% (
    echo ^<html^>^<head^>^<style^>table {border-collapse: collapse; width: 100%%;} th, td {border: 1px solid #ddd; padding: 8px;} th {background-color: #f2f2f2;} tbody {display: block; height: 400px; overflow-y: scroll;} tr {display: table; width: 100%%; table-layout: fixed;}^</style^>^</head^>^<body^> > %HTMLFILE%
    echo ^<h2^>Task Execution Log^</h2^> >> %HTMLFILE%
    echo ^<table^> >> %HTMLFILE%
    echo ^<thead^>^<tr^>^<th^>Timestamp^</th^>^<th^>Script^</th^>^<th^>Status^</th^>^</tr^>^</thead^> >> %HTMLFILE%
    echo ^<tbody^> >> %HTMLFILE%
)


:: ---------- Run Script 4 ----------
echo Running backup_meal_allocations.py at %date% %time% >> %LOGFILE%
%PYTHON_EXE% %SCRIPT4% >> %LOGFILE% 2>&1
if %ERRORLEVEL% neq 0 (
    echo FAILED: backup_meal_allocations.py at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>backup_meal_allocations.py^</td^>^<td^>FAILED^</td^>^</tr^> >> %HTMLFILE%
) else (
    echo SUCCESS: backup_meal_allocations.py completed at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>backup_meal_allocations.py^</td^>^<td^>SUCCESS^</td^>^</tr^> >> %HTMLFILE%
)

:: ---------- Final row for all tasks ----------
echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>All Backup^</td^>^<td^>Finished^</td^>^</tr^> >> %HTMLFILE%

:: ---------- Done ----------
echo. >> %LOGFILE%
exit /b 0
