# iterm-scripts

iTerm2 の Python API スクリプト置き場です。

## スクリプト

| ファイル | 概要 |
|---|---|
| `mru_tabs.py` | タブを最終アクティブ時刻順にソートします（右端が最新）。5秒のデバウンス付きです。 |

## セットアップ

1. iTerm2 の **Preferences > General > Magic > Enable Python API** を有効にします
2. `AutoLaunch` ディレクトリに symlink を作成します

```bash
ln -s /path/to/iterm-scripts/mru_tabs.py \
  "$HOME/Library/Application Support/iTerm2/Scripts/AutoLaunch/mru_tabs.py"
```

3. iTerm2 を再起動するか、**Scripts > AutoLaunch > mru_tabs.py** で起動します
