@echo off
rem Avvia Jupyter Notebook con il Python embeddable nella cartella Python
rem accanto a questo file e apre seminario.ipynb nel browser predefinito.
rem I percorsi sono relativi alla cartella di questo file (%~dp0), quindi
rem funziona in qualunque cartella in cui venga estratto l'archivio.
rem Lavora direttamente nella cartella Seminario accanto a questo file;
rem configurazione, dati di runtime, checkpoint (.ipynb_checkpoints),
rem documenti virtuali LSP e profilo IPython vanno nella cartella temporanea
rem (%TEMP%\Seminario) per tenere pulita sia questa cartella sia il profilo
rem utente di Windows.
rem Per chiudere Jupyter: File > Shut Down nel browser,
rem oppure premere due volte Ctrl+C in questa finestra.
setlocal
echo Avvio di Jupyter Notebook in corso...
set "RADICE=%~dp0"
set "PY_EXE=%RADICE%Python\python.exe"
set "LAVORO=%RADICE%Seminario"
set "BASE=%TEMP%\Seminario"
set "CHECKPOINTS=%BASE%\checkpoints"

if not exist "%PY_EXE%" (
  echo Errore: Python non trovato in "%PY_EXE%"
  pause
  exit /b 1
)

if not exist "%LAVORO%" (
  echo Errore: cartella Seminario non trovata in "%LAVORO%"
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

rem Configurazione, dati, file di runtime, checkpoint di Jupyter,
rem documenti virtuali LSP e profilo IPython nella cartella temporanea
rem invece che nel profilo utente o nella cartella Seminario.
set "JUPYTER_CONFIG_DIR=%BASE%\jupyter\config"
set "JUPYTER_DATA_DIR=%BASE%\jupyter\data"
set "JUPYTER_RUNTIME_DIR=%BASE%\jupyter\runtime"
set "IPYTHONDIR=%BASE%\ipython"
set "JP_LSP_VIRTUAL_DIR=%BASE%\lsp"
set "JUPYTER_PREFER_ENV_PATH=1"

if not exist "%CHECKPOINTS%" mkdir "%CHECKPOINTS%"

cd /d "%LAVORO%"
"%PY_EXE%" -I -B -m notebook "--FileCheckpoints.root_dir=%CHECKPOINTS%" "%LAVORO%\seminario.ipynb"
if errorlevel 1 pause
endlocal
