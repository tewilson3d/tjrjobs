@echo off
setlocal enabledelayedexpansion
REM ---------------------------------------------------------------------------
REM  watcher-tick.cmd  --  one tick of the job-hunter watcher.
REM
REM  Called by the JobHunterWatcher scheduled task. Does the cheap checks itself
REM  and only launches Claude when there is real work, so an idle tick costs a
REM  couple of file reads instead of tokens.
REM
REM  Run it by hand any time to test:  scripts\watcher-tick.cmd
REM  Add  --verbose  to see each decision on the console.
REM ---------------------------------------------------------------------------

set "REPO=e:\Apps\job-hunter"
set "VAULT=%USERPROFILE%\Documents\Obsidian Vault\Career"
set "CONTROL=%VAULT%\Watcher.md"
set "WORKDIR=%REPO%\scratch\watcher"
set "LOCK=%WORKDIR%\tick.lock"
set "LOG=%WORKDIR%\watcher.log"
set "VERBOSE=0"
if /i "%~1"=="--verbose" set "VERBOSE=1"

if not exist "%WORKDIR%" mkdir "%WORKDIR%" 2>nul

call :stamp
set "TS=!STAMP!"

REM --- 1. switch -------------------------------------------------------------
if not exist "%CONTROL%" (
  call :say "no control file at %CONTROL% - nothing to do"
  exit /b 0
)
findstr /r /c:"^watcher: *on" "%CONTROL%" >nul 2>&1
if errorlevel 1 (
  call :say "watcher is off"
  exit /b 0
)

REM --- 2. is there work? -----------------------------------------------------
set "WORK="

REM  NOTE: `for %%F in ("path\*.md")` does NOT expand a wildcard when the pattern
REM  is quoted - cmd treats it as one literal item, which made every tick look
REM  like it had work. Use `dir /b` instead.

REM 2a. vault inbox: any .md that is not the README
for /f "delims=" %%F in ('dir /b "%VAULT%\Inbox\*.md" 2^>nul') do (
  if /i not "%%~nxF"=="README.md" set "WORK=vault-inbox"
)

REM 2b. repo inbox: any file in the queue subfolders that is not a .gitkeep
if not defined WORK (
  for %%D in (resumes job-descriptions notes) do (
    for /f "delims=" %%F in ('dir /b /a-d "%REPO%\inbox\%%D" 2^>nul') do (
      if /i not "%%~nxF"==".gitkeep" set "WORK=repo-inbox"
    )
  )
)

REM 2c. an unchecked command box
if not defined WORK (
  findstr /r /c:"^- \[ \]" "%CONTROL%" >nul 2>&1
  if not errorlevel 1 set "WORK=commands"
)

if not defined WORK (
  call :say "on, but nothing to do"
  exit /b 0
)

REM --- 3. lock ---------------------------------------------------------------
if exist "%LOCK%" (
  call :say "previous tick still running - skipping"
  exit /b 0
)
echo %TS% > "%LOCK%"

REM --- 4. run ----------------------------------------------------------------
call :say "work found (!WORK!) - invoking claude"
echo. >> "%LOG%"
echo ===== %TS%  trigger=!WORK! ===== >> "%LOG%"

pushd "%REPO%"
REM  --permission-mode acceptEdits: nobody is here to answer a prompt, and writing
REM  files is the entire job. The hard rules in WATCHER.md are what keep it bounded,
REM  not the permission dialog.
REM
REM  --model sonnet (Te, 2026-08-31): cost control. The watcher is unattended and can
REM  tick many times a day, so it runs on Sonnet regardless of what any interactive
REM  session is using. The model here is independent of the model in a chat session.
REM  Change this one string to move the watcher to another model.
call claude -p --model sonnet --permission-mode acceptEdits "Read WATCHER.md in this repo and follow it exactly for one tick. Trigger for this run: !WORK!." >> "%LOG%" 2>&1
set "RC=!ERRORLEVEL!"
popd

del "%LOCK%" 2>nul
call :say "tick finished rc=!RC!"
exit /b 0

REM ---------------------------------------------------------------------------
:stamp
REM %date% format varies by locale, so do not parse it - log it raw.
set "STAMP=%date% %time:~0,5%"
exit /b 0

:say
echo %TS% %~1 >> "%LOG%"
if "%VERBOSE%"=="1" echo %~1
exit /b 0
