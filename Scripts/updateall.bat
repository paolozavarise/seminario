@echo off
rem Aggiorna i pacchetti Python dell'ambiente portabile nella cartella
rem ..\Python rispetto a questo script.
rem I percorsi sono relativi alla cartella di questo file (%~dp0), quindi
rem funziona da qualunque directory corrente e in qualunque posizione si trovi
rem la cartella del progetto.
setlocal
set "SCRIPTS_DIR=%~dp0"
for %%I in ("%SCRIPTS_DIR%..\Python") do set "PY_DIR=%%~fI"
set "PY_EXE=%PY_DIR%\python.exe"
set "UPD_SCRIPT=%SCRIPTS_DIR%updateall.py"

if not exist "%PY_EXE%" (
  echo Errore: Python non trovato in "%PY_EXE%"
  exit /b 1
)

if not exist "%UPD_SCRIPT%" (
  echo Errore: script non trovato in "%UPD_SCRIPT%"
  exit /b 1
)

rem Rimuove eventuali variabili PYTHON* ereditate dal sistema per evitare
rem interferenze con l'ambiente embeddable.
for /f "delims==" %%V in ('set PYTHON 2^>nul') do set "%%V="

rem Isola il PATH sul Python portabile e sui comandi di sistema di base,
rem cosi' nessun sottoprocesso invoca altre installazioni Python di sistema.
set "PATH=%PY_DIR%;%PY_DIR%\Scripts;%SystemRoot%\system32;%SystemRoot%;%SystemRoot%\System32\Wbem;%SystemRoot%\System32\WindowsPowerShell\v1.0"

"%PY_EXE%" -I -B "%UPD_SCRIPT%" %*
set "EXIT_CODE=%ERRORLEVEL%"
endlocal & exit /b %EXIT_CODE%
