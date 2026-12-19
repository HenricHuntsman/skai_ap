# Skai

Skai includes a [Python terminal assistant](skterminal/) that communicates with Ollama and a separate collection of [Firefox extension packages](skaifox/).

## Terminal setup

Skai can create, move and delete files. Use a dedicated test directory and keep personal files elsewhere. Optional web searches send queries to an external service.

```sh
git clone https://github.com/HenricHuntsman/skai_ap.git
cd skai_ap
python3 -m venv .venv
. .venv/bin/activate
python -m pip install requests
```

## Choose a workspace and model

The default working folder is `~/.local/share/skai/skai_home`. Earlier versions used a machine-specific drive. Existing files stay in their original location. To keep using a previous workspace, specify its absolute path with `SKAI_HOME`.

Start Ollama and run `ollama list`. Choose an installed model for `SKAI_MODEL`. The default is `qwen2.5:14b`. The terminal talks to `http://localhost:11434/api/chat`.

```sh
export SKAI_HOME="$HOME/.local/share/skai/skai_home"
export SKAI_MODEL="qwen2.5:14b"
python skterminal/main.py
```

## Saved memory and tests

Session memory stays in `skterminal/.skai_memory.json`, separate from the working folder. Git ignores the memory file and temporary copies. Keep this file private. The program writes a temporary copy before replacing saved memory. If loading fails, preserve the existing file before restoring a known good backup.

Run `python3 -m unittest discover -s tests -v` to test folder selection and persistence without an Ollama server. See [terminal checks](.github/workflows/terminal.yml) for the automated checks.

## Guida in italiano

Skai include un assistente da terminale e pacchetti separati per Firefox. Per il terminale servono Python 3, `requests` e Ollama. Scegli una cartella di prova dedicata con `SKAI_HOME` e un modello installato con `SKAI_MODEL`. I file delle versioni precedenti restano nella posizione originale. L’assistente può modificare ed eliminare file. La ricerca sul web può inviare richieste a servizi esterni. Mantieni privata la memoria locale in `skterminal/.skai_memory.json`.
