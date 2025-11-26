@echo off
setlocal

:: ---------- CONFIG ----------
set LOGFILE="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\task_log.txt"
set HTMLFILE="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\task_log.html"

set PYTHON_EXE="C:\Users\Sanjey.Asirvatham\AppData\Local\Programs\Python\Python311\pythonw.exe"
set SCRIPT1="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\insert_excel_mysql_employee.py"
set SCRIPT3="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\insert_excel_mysql_employee_category.py"
set SCRIPT4="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\delete_meal_allocations.py"
set SCRIPT5="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\next_five_days.py"
set SCRIPT6="C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\new_meal_allocations.py"

:: ---------- Create HTML file if it does not exist ----------
if not exist %HTMLFILE% (
    echo ^<html^>^<head^>^<style^>table {border-collapse: collapse; width: 100%%;} th, td {border: 1px solid #ddd; padding: 8px;} th {background-color: #f2f2f2;} tbody {display: block; height: 400px; overflow-y: scroll;} tr {display: table; width: 100%%; table-layout: fixed;}^</style^>^</head^>^<body^> > %HTMLFILE%
    echo ^<h2^>Task Execution Log^</h2^> >> %HTMLFILE%
    echo ^<table^> >> %HTMLFILE%
    echo ^<thead^>^<tr^>^<th^>Timestamp^</th^>^<th^>Script^</th^>^<th^>Status^</th^>^</tr^>^</thead^> >> %HTMLFILE%
    echo ^<tbody^> >> %HTMLFILE%
)

:: ---------- Run Script 1 ----------
echo Running insert_excel_mysql_employee.py at %date% %time% >> %LOGFILE%
%PYTHON_EXE% %SCRIPT1% >> %LOGFILE% 2>&1
if %ERRORLEVEL% neq 0 (
    echo FAILED: insert_excel_mysql.py at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>insert_excel_mysql_employee.py^</td^>^<td^>FAILED^</td^>^</tr^> >> %HTMLFILE%
) else (
    echo SUCCESS: insert_excel_mysql.py completed at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>insert_excel_mysql_employee.py^</td^>^<td^>SUCCESS^</td^>^</tr^> >> %HTMLFILE%
)

:: ---------- Run Script 3 ----------
echo Running insert_excel_mysql_employee_category.py at %date% %time% >> %LOGFILE%
%PYTHON_EXE% %SCRIPT3% >> %LOGFILE% 2>&1
if %ERRORLEVEL% neq 0 (
    echo FAILED: insert_excel_mysql_employee_category.py at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>insert_excel_mysql_employee_category.py^</td^>^<td^>FAILED^</td^>^</tr^> >> %HTMLFILE%
) else (
    echo SUCCESS: insert_excel_mysql_employee_category.py completed at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>insert_excel_mysql_employee_category.py^</td^>^<td^>SUCCESS^</td^>^</tr^> >> %HTMLFILE%
)

:: ---------- Run Script 4 ----------
echo Running delete_meal_allocations.py at %date% %time% >> %LOGFILE%
%PYTHON_EXE% %SCRIPT4% >> %LOGFILE% 2>&1
if %ERRORLEVEL% neq 0 (
    echo FAILED: delete_meal_allocations.py at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>delete_meal_allocations.py^</td^>^<td^>FAILED^</td^>^</tr^> >> %HTMLFILE%
) else (
    echo SUCCESS: delete_meal_allocations.py completed at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>delete_meal_allocations.py^</td^>^<td^>SUCCESS^</td^>^</tr^> >> %HTMLFILE%
)

:: ---------- Run Script 6 ----------
echo Running new_meal_allocations.py at %date% %time% >> %LOGFILE%
%PYTHON_EXE% %SCRIPT6% >> %LOGFILE% 2>&1
if %ERRORLEVEL% neq 0 (
    echo FAILED: new_meal_allocations.py at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>new_meal_allocations.py^</td^>^<td^>FAILED^</td^>^</tr^> >> %HTMLFILE%
) else (
    echo SUCCESS: new_meal_allocations.py completed at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>new_meal_allocations.py^</td^>^<td^>SUCCESS^</td^>^</tr^> >> %HTMLFILE%
)


:: ---------- Run Script 5 ----------
echo Running next_five_days.py at %date% %time% >> %LOGFILE%
%PYTHON_EXE% %SCRIPT5% >> %LOGFILE% 2>&1
if %ERRORLEVEL% neq 0 (
    echo FAILED: next_five_days.py at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>next_five_days.py^</td^>^<td^>FAILED^</td^>^</tr^> >> %HTMLFILE%
) else (
    echo SUCCESS: next_five_days.py completed at %date% %time% >> %LOGFILE%
    echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>next_five_days.py^</td^>^<td^>SUCCESS^</td^>^</tr^> >> %HTMLFILE%
)

:: ---------- Final row for all tasks ----------
echo ^<tr^>^<td^>%date% %time%^</td^>^<td^>All Tasks^</td^>^<td^>Finished^</td^>^</tr^> >> %HTMLFILE%

:: ---------- Done ----------
echo. >> %LOGFILE%
exit /b 0



