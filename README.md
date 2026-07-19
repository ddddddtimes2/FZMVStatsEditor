

# FZMV Stats Editor

## Build instructions

Run instructions while located inside the root folder

### Windows

```shell
uv venv
uv sync
uv run pyinstaller --onefile --windowed --name "FZMV Stats Editor" ./src/main.py
```

### Linux

```shell
uv venv
uv sync
uv run pyinstaller --onefile --name "FZMV Stats Editor" ./src/main.py
```
