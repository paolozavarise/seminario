# Seminario IA

Ambiente **portabile e pronto all'uso** per Windows 64-bit con **Python** e **Jupyter Notebook** già inclusi: non richiede installazioni né privilegi di amministratore.

## Istruzioni

1. Cliccate su **Code** (il bottone verde) e selezionate **Download ZIP**.
2. Scompattate l'archivio in una directory a piacere.
3. Lanciate `welcome.bat`.

Si aprirà automaticamente il browser predefinito sul notebook `seminario.ipynb`.  
Per chiudere Jupyter in modo pulito: **File > Shut Down** nel browser, oppure premere due volte `Ctrl+C` nella finestra del prompt.

> **Nota sulla connessione:** l'ambiente Python/Jupyter gira completamente in locale, ma la cella di esempio con la mappa (`folium`) carica le mappe da OpenStreetMap tramite Leaflet e quindi richiede l'accesso a Internet.

---

## Vantaggi rispetto alle soluzioni cloud (Colab, Kaggle, ecc.)

L'esecuzione in locale tramite questo ambiente portabile offre diversi vantaggi concreti rispetto alle piattaforme notebook in cloud come Google Colab, Kaggle Notebooks o Binder:

- **Nessun account né registrazione:** non richiede account Google, Kaggle o profili personali/aziendali, né l'accettazione di condizioni d'uso di servizi esterni. Si scarica, si estrae e si avvia con un doppio clic su `welcome.bat`.
- **Privacy, sicurezza e conformità dei dati:** codice, notebook e dati restano interamente sulla propria macchina senza mai transitare su server di terze parti. È quindi utilizzabile anche con dati riservati e in reti aziendali o istituzionali in cui i servizi cloud sono limitati o bloccati da policy/firewall.
- **Zero timeout, limiti di sessione o code:** nessuna disconnessione automatica per inattività, nessun limite di durata della sessione e nessuna perdita improvvisa delle variabili in memoria o dei file temporanei.
- **Persistenza immediata e accesso diretto ai file locali:** le modifiche vengono salvate sul posto nella cartella `Seminario/` senza dover montare Google Drive, ricaricare file a ogni riavvio o gestire sincronizzazioni manuali.
- **Ambiente riproducibile e controllato:** la versione di Python e tutte le librerie sono già incluse e fissate. Non occorre reinstallare pacchetti a ogni avvio di sessione e non c'è il rischio che aggiornamenti improvvisi del runtime cloud introducano incompatibilità durante il seminario.
- **Indipendenza dalla connessione Internet:** l'intero stack Python/Jupyter gira offline in locale, rendendo l'esperienza fluida anche in aule con Wi-Fi assente o sovraccarico *(fanno eccezione solo eventuali celle che interrogano risorse web esterne, come le tessere cartografiche OpenStreetMap di `folium`)*.
- **Portabile e non invasivo:** a differenza delle installazioni locali tradizionali, non richiede privilegi di amministratore, non sporca il sistema né il profilo utente e può essere distribuito anche su chiavetta USB o cartella condivisa e rimosso semplicemente cancellando la directory.
- **Nessun costo ricorrente o vincolo di piattaforma:** pieno controllo sull'ambiente e sul proprio hardware, senza abbonamenti (es. piani Pro/Pro+) né limiti di spazio su disco imposti dal provider cloud.

---

## Python incluso e librerie installate

Il repository contiene una distribuzione **CPython 3.15.3 (64-bit, `win-amd64`)** basata sul pacchetto ufficiale *Windows embeddable* di Python, già preconfigurata per eseguire codice e notebook senza dipendere da eventuali altre installazioni Python presenti sul PC.

All'interno di `Python\Lib\site-packages` sono preinstallati **97 pacchetti** (tra librerie principali e relative dipendenze):

- **Ambiente Jupyter e notebook interattivi**
  - `notebook` `7.6.6`, `jupyterlab` `4.6.7`, `jupyter_server` `2.21.2`, `jupyterlab_server` `2.29.0`, `jupyter_client` `8.10.0`, `jupyter_core` `5.9.1`, `jupyter-lsp` `2.3.1`, `jupyter_server_terminals` `0.5.4`
  - `ipython` `9.19.1`, `ipykernel` `7.4.0`, `debugpy` `1.8.22` (supporto debugger), `jedi` `0.20.2` (autocompletamento), `prompt_toolkit` `3.0.53`, `Pygments` `2.21.0`
  - `nbformat` `5.11.1`, `nbclient` `0.11.0`, `nbconvert` `7.18.0`
  - Infrastruttura server, WebSocket, terminale e rendering: `tornado` `6.6.2`, `pyzmq` `27.3.0`, `anyio` `4.16.0`, `httpx` `0.29.0`, `pywinpty` `3.1.2`, `terminado` `0.19.0`, `Jinja2` `3.1.6`, `beautifulsoup4` `4.15.0`, `bleach` `6.4.0`, `mistune` `3.4.0`, `PyYAML` `6.0.4`, `jsonschema` `4.26.0`, `babel` `2.19.0`, `psutil` `7.2.2`, `Send2Trash` `2.2.0`
- **Mappe, calcolo numerico e richieste HTTP**
  - `folium` `1.0.0` (mappe interattive Leaflet.js) con `branca` `0.8.2` e `xyzservices` `2026.9.1`
  - `numpy` `2.5.5` (calcolo numerico su array, incluse le librerie native `numpy.libs`)
  - `requests` `2.34.2`, `urllib3` `2.8.0`, `certifi` `2026.11.20`
- **Gestione pacchetti**
  - `pip` `26.3.1` (incluso, per installare all'occorrenza pacchetti aggiuntivi nell'ambiente portabile)

<details>
<summary>Elenco completo dei 97 pacchetti installati</summary>

```text
anyio==4.16.0
argon2-cffi==25.1.0
argon2-cffi-bindings==26.2.0
arrow==1.4.0
asttokens==3.0.2
async-lru==2.5.0
attrs==26.1.0
babel==2.19.0
beautifulsoup4==4.15.0
bleach==6.4.0
branca==0.8.2
certifi==2026.11.20
cffi==2.1.1
charset-normalizer==3.5.3
colorama==0.4.6
comm==0.2.3
debugpy==1.8.22
defusedxml==0.7.1
executing==2.3.0
fastjsonschema==2.22.3
folium==1.0.0
fqdn==1.6.0
h11==0.16.0
httpcore==1.0.9
httpx==0.29.0
idna==3.22
ipykernel==7.4.0
ipython==9.19.1
ipython_pygments_lexers==1.2.0
isoduration==20.11.0
jedi==0.20.2
Jinja2==3.1.6
json5==0.17.3
jsonpointer==3.12
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
jupyter-events==0.12.1
jupyter-lsp==2.3.1
jupyter_builder==1.3.1
jupyter_client==8.10.0
jupyter_core==5.9.1
jupyter_server==2.21.2
jupyter_server_terminals==0.5.4
jupyterlab==4.6.7
jupyterlab_pygments==0.3.0
jupyterlab_server==2.29.0
lark==1.3.1
MarkupSafe==3.0.4
matplotlib-inline==0.2.2
mistune==3.4.0
nbclient==0.11.0
nbconvert==7.18.0
nbformat==5.11.1
nest-asyncio2==1.7.4
notebook==7.6.6
notebook_shim==0.2.4
numpy==2.5.5
packaging==26.4
pandocfilters==1.5.1
parso==0.8.8
pip==26.3.1
platformdirs==4.14.10
prometheus_client==0.26.0
prompt_toolkit==3.0.53
psutil==7.2.2
pure_eval==0.2.4
pycparser==3.12
Pygments==2.21.0
python-dateutil==4.0.0
python-json-logger==4.2.0
pywinpty==3.1.2
PyYAML==6.0.4
pyzmq==27.3.0
referencing==0.37.0
requests==2.34.2
rfc3339-validator==0.1.4
rfc3986-validator==0.1.1
rfc3987-syntax==1.1.0
rpds-py==2026.9.1
Send2Trash==2.2.0
six==1.17.0
soupsieve==4.1.4
stack-data==0.6.3
terminado==0.19.0
tinycss2==1.5.1
tornado==6.6.2
traitlets==5.16.1
turbohtml==1.16.5
typing_extensions==4.16.0
tzdata==2026.6
uri-template==1.3.0
urllib3==2.8.0
wcwidth==0.9.6
webcolors==25.10.0
webencodings==0.6.1
websocket-client==1.9.2
xyzservices==2026.9.1
```

</details>

---

## Dettagli tecnici del repository

### Struttura

```text
.
├── welcome.bat          # Launcher Windows portabile e isolato
├── Scripts/             # Script di manutenzione dell'ambiente (con percorsi relativi)
│   ├── updateall.bat    # Aggiorna i pacchetti del Python portabile
│   └── updateall.py
├── Seminario/
│   └── seminario.ipynb  # Notebook del seminario
└── Python/              # CPython 3.15.3 embeddable (win-amd64) + 97 pacchetti
    ├── python.exe
    ├── python315.zip    # Libreria standard compressa
    ├── python315._pth   # Abilita `import site` per caricare site-packages
    ├── Lib/             # site-packages (con bytecode .pyc precompilato)
    ├── Scripts/         # Eseguibili dei pacchetti (jupyter, pip, ecc.)
    ├── share/           # Asset Jupyter, kernelspec python3, template nbconvert, xyzservices
    └── etc/             # Configurazione delle estensioni Jupyter server/notebook
```

### Come funziona `welcome.bat`

Lo script è progettato per funzionare in modo completamente **portabile e isolato** direttamente dalla cartella in cui viene estratto l'archivio:

- **Percorsi relativi (`%~dp0`)**: non usa percorsi assoluti, quindi la cartella può essere spostata ovunque o su qualsiasi lettera di unità (`C:`, `D:`, `E:`, ...).
- **Lavoro diretto nella cartella `Seminario/`**: `welcome.bat` avvia Jupyter direttamente su `Seminario\seminario.ipynb` nella cartella del repository/estrazione, senza copiare i file in `%TEMP%`. Le modifiche salvate dal browser aggiornano quindi direttamente il notebook sul posto.
- **Stato e file accessori isolati in `%TEMP%\Seminario`**: configurazione, dati, file di runtime di Jupyter, checkpoint dei notebook (`.ipynb_checkpoints`, tramite `--FileCheckpoints.root_dir`), documenti virtuali LSP (`JP_LSP_VIRTUAL_DIR`) e profilo IPython vengono reindirizzati sotto `%TEMP%\Seminario` (`JUPYTER_CONFIG_DIR`, `JUPYTER_DATA_DIR`, `JUPYTER_RUNTIME_DIR`, `IPYTHONDIR`, `JP_LSP_VIRTUAL_DIR` e `JUPYTER_PREFER_ENV_PATH=1`), evitando di toccare il profilo utente di Windows o di sporcare la cartella del repository con file di stato/checkpoint.
- **Isolamento dall'ambiente di sistema**:
  - vengono rimosse tutte le variabili d'ambiente `PYTHON*` ereditate dal sistema (così non interferiscono nemmeno con i kernel);
  - `PATH` viene ristretto a `Python\`, `Python\Scripts\` e alle sole directory essenziali di Windows (`System32`, `Windows`, `Wbem`, `WindowsPowerShell`), garantendo che sia il server che i sottoprocessi usino sempre questo interprete ed evitando che JupyterLab invochi eventuali installazioni di Node.js/yarn di sistema bloccando l'avvio;
  - l'avvio avviene con `python.exe -I -B -m notebook ...` (`-I` modalità isolata; `-B` insieme a `PYTHONDONTWRITEBYTECODE=1` impedisce la scrittura di nuovi file `.pyc` nella cartella `Python/`).
- **Python embeddable & bytecode precompilato**: in `Python\python315._pth` è decommentato `import site` per abilitare `Lib\site-packages`; i moduli sono già accompagnati dai `.pyc` precompilati (~56 MB), così l'avvio rimane rapido pur con `-B` attivo.
- **Kernelspec portabile**: `Python\share\jupyter\kernels\python3\kernel.json` avvia `python -m ipykernel_launcher`, che grazie al `PATH` isolato risolve sempre il `python.exe` incluso nel repository.
- **Patch locale a `jupyter_server`**: i file `jupyter_server/services/kernels/websocket.py` e `jupyter_server/services/kernels/connection/channels.py` includono una correzione applicata in locale per risolvere una *race condition* WebSocket al riavvio/chiusura rapida del kernel (gestione sicura delle disconnessioni che avvengono durante `prepare()`/`connect()`/`disconnect()`).

---

## Spazio richiesto su disco

| Voce | Dimensione effettiva | Spazio su disco (NTFS, cluster 4 KB) | Note |
| :--- | :---: | :---: | :--- |
| **Download ZIP da GitHub** | ~**109 MB** | ~**109 MB** | Archivio compresso (senza `.git`) |
| **Cartella estratta dallo ZIP** | ~**309 MB** | ~**352 MB** | ~17.346 file (tutto il necessario per eseguire il seminario) |
| **Clone Git completo (`git clone`)** | ~**403 MB** | ~**446 MB** | Include anche la directory `.git/` (~94 MB) |
| **Dati a runtime (`%TEMP%\Seminario`)** | pochi MB | pochi MB | Configurazione, dati, runtime, checkpoint (`.ipynb_checkpoints`) e profilo IPython |

**Spazio libero consigliato prima di iniziare:** almeno **500 MB** (considerando temporaneamente insieme lo ZIP scaricato e la cartella estratta).

### Dettaglio dell'occupazione per componente (cartella estratta)

- `Python/Lib/` (`site-packages`, 16.735 file, inclusi ~56 MB di `.pyc`): **~262 MB**  
  *(i pacchetti più pesanti: `numpy` + `numpy.libs` ~52 MB, `babel` ~32 MB, `debugpy` ~31 MB, `jupyterlab` ~24 MB, `notebook` ~16 MB, `jedi` ~14 MB, `pip` ~12 MB)*
- `Python/` root (eseguibili, DLL OpenSSL/SQLite/VC++, `python315.zip`, estensioni `.pyd`): **~25 MB**
- `Python/share/` (asset Jupyter, kernelspec, template `nbconvert`, `xyzservices`): **~18 MB**
- `Python/Scripts/`: **~4 MB**
- `Seminario/`, `Scripts/`, `welcome.bat`, `README.md`: **< 30 KB**
