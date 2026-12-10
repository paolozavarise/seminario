@echo off
rem Avvia Jupyter Notebook con il Python embeddable nella cartella Python
rem accanto a questo file e apre seminario.ipynb nel browser predefinito.
rem I percorsi sono relativi alla cartella di questo file (%~dp0), quindi
rem funziona con qualunque lettera di unita' (D:, E:, ...).
rem Jupyter non scrive nulla qui: lavora su una copia della cartella
rem Seminario nella cartella temporanea di Windows (%TEMP%\Seminario).
rem Per chiudere Jupyter: File > Shut Down nel browser,
rem oppure premere due volte Ctrl+C in questa finestra.
setlocal
echo Avvio di Jupyter Notebook in corso...
set "RADICE=%~dp0"
set "PY_EXE=%RADICE%Python\python.exe"
set "SORGENTE=%RADICE%Seminario"
set "BASE=%TEMP%\Seminario"
set "LAVORO=%BASE%\notebook"

if not exist "%PY_EXE%" (
  echo Errore: Python non trovato in "%PY_EXE%"
  pause
  exit /b 1
)

rem Copia il materiale nella cartella di lavoro. I file modificati in
rem Jupyter (piu' recenti dell'originale) non vengono sovrascritti.
robocopy "%SORGENTE%" "%LAVORO%" /E /XO /R:1 /W:1 /XD .ipynb_checkpoints __pycache__ /NFL /NDL /NJH /NJS /NP >nul
if errorlevel 8 (
  echo Errore nella copia di %SORGENTE% in %LAVORO%
  pause
  exit /b 1
)

rem Toglie le variabili PYTHON* del sistema, cosi' non arrivano nemmeno
rem ai kernel (i processi che eseguono le celle), e impedisce ai kernel
rem di scrivere file .pyc (per il server ci pensa l'opzione -B).
for /f "delims==" %%V in ('set PYTHON 2^>nul') do set "%%V="
set "PYTHONDONTWRITEBYTECODE=1"

rem Isola il PATH sul Python embeddable e sui comandi di sistema di base:
rem garantisce che anche i sottoprocessi usino questo Python ed evita che
rem JupyterLab esegua eventuali Node.js/yarn di sistema bloccando l'avvio.
set "PATH=%RADICE%Python;%RADICE%Python\Scripts;%SystemRoot%\system32;%SystemRoot%;%SystemRoot%\System32\Wbem;%SystemRoot%\System32\WindowsPowerShell\v1.0"

rem Configurazione, dati e file di runtime di Jupyter e profilo IPython
rem nella cartella temporanea invece che nel profilo utente.
set "JUPYTER_CONFIG_DIR=%BASE%\jupyter\config"
set "JUPYTER_DATA_DIR=%BASE%\jupyter\data"
set "JUPYTER_RUNTIME_DIR=%BASE%\jupyter\runtime"
set "IPYTHONDIR=%BASE%\ipython"
set "JUPYTER_PREFER_ENV_PATH=1"

cd /d "%LAVORO%"
"%PY_EXE%" -I -B -m notebook "%LAVORO%\seminario.ipynb"
if errorlevel 1 pause
endlocal
