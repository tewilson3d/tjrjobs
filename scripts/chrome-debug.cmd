@echo off
REM ---------------------------------------------------------------------------
REM  chrome-debug.cmd  -- launch Chrome with a debug port so Claude can fill
REM  application forms in the window you are already using.
REM
REM  Usage:  double-click, or  scripts\chrome-debug.cmd  [url]
REM
REM  Why a separate profile directory: Chrome refuses to open a debug port on a
REM  profile that is already running. This uses a dedicated "JobHunt" profile,
REM  so sign in to LinkedIn / Workday / Google inside it once and it stays
REM  signed in for every future session.
REM
REM  SECURITY: while this is running, any local process can drive this browser.
REM  Close the window when you are done applying.
REM ---------------------------------------------------------------------------

set "PORT=9222"
set "PROFILE=%LOCALAPPDATA%\JobHunterChrome"

set "CHROME=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" (
  echo Could not find chrome.exe. Edit CHROME in this file to point at it.
  pause
  exit /b 1
)

echo Launching Chrome with remote debugging on port %PORT%
echo Profile: %PROFILE%
echo.
echo Leave this browser open, then tell Claude "apply to ^<company^>".
echo.

start "" "%CHROME%" --remote-debugging-port=%PORT% --user-data-dir="%PROFILE%" %1
