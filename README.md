# Skai

Skai includes a [Python terminal assistant](skterminal/) that communicates with Ollama and a separate collection of [Firefox extension packages](skaifox/).

## Terminal setup

The assistant can create, move and delete files. Before starting it, set `SKAI_HOME` in [config.py](skterminal/config.py) to an empty directory dedicated to testing. The checked-in path is specific to the original developer’s machine. Keep personal files outside that directory.

Check that Ollama is running and that `MODEL` matches an installed model. The default is `qwen2.5:14b` at `http://localhost:11434/api/chat`. The optional web search code can send queries to an external service.

```sh
git clone https://github.com/HenricHuntsman/skai_ap.git
cd skai_ap
python3 -m venv .venv
. .venv/bin/activate
python -m pip install requests
```

After configuring the test directory and model, launch the assistant from the repository root.

```sh
python skterminal/main.py
```

## Guida in italiano

Skai comprende un assistente da terminale in Python e pacchetti separati per Firefox. Per il terminale servono Python 3, `requests` e Ollama. Prima di eseguire il programma, modifica `SKAI_HOME` in [config.py](skterminal/config.py) e scegli una cartella di prova vuota. L’assistente può modificare ed eliminare file. Imposta `MODEL` sul nome di un modello installato. La ricerca sul web può inviare richieste a servizi esterni.
