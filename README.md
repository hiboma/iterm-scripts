# iterm-scripts

A collection of iTerm2 Python API scripts.

## Scripts

| File | Description |
|---|---|
| `mru_tabs.py` | Sorts tabs by last active time (most recent on the right). Uses a 5-second debounce. |

## Setup

1. Enable **Preferences > General > Magic > Enable Python API** in iTerm2.
2. Run `make install` to create symlinks in the AutoLaunch directory.
3. Restart iTerm2 or launch from **Scripts > AutoLaunch**.

```bash
make install
```

To remove the symlinks:

```bash
make uninstall
```
