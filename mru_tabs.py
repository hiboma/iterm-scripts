#!/usr/bin/env python3
"""MRU Tabs - タブを最終アクティブ時刻順にソートする iTerm2 スクリプト

仕様:
- タブを選択するたびに、そのタブの最終アクティブ時刻を記録します。
- 右端が最近使ったタブ、左端が最も古いタブになるようにソートします。
- ソートは 5 秒のデバウンス後に実行されます（連続切替時の並び替えを抑制します）。
- スクリプト起動前から存在するタブは、一度選択するまでソート対象外です。
  未選択のタブはタイムスタンプ 0 として扱われ、左端に留まります。
- AutoLaunch に配置しているため、iTerm2 起動時に自動で常駐します。
"""

import asyncio
import time
import iterm2

DEBOUNCE_SECONDS = 5

async def main(connection):
    app = await iterm2.async_get_app(connection)
    tab_last_active = {}
    pending_sort_task = None

    async def sort_tabs():
        window = app.current_terminal_window
        if not window:
            return
        tabs = list(window.tabs)
        if len(tabs) <= 1:
            return
        sorted_tabs = sorted(
            tabs,
            key=lambda t: tab_last_active.get(t.tab_id, 0),
        )
        if [t.tab_id for t in tabs] != [t.tab_id for t in sorted_tabs]:
            await window.async_set_tabs(sorted_tabs)

    async def schedule_sort():
        nonlocal pending_sort_task

        async def debounced():
            await asyncio.sleep(DEBOUNCE_SECONDS)
            await sort_tabs()

        if pending_sort_task and not pending_sort_task.done():
            pending_sort_task.cancel()
        pending_sort_task = asyncio.ensure_future(debounced())

    async with iterm2.FocusMonitor(connection) as monitor:
        while True:
            update = await monitor.async_get_next_update()
            if update.selected_tab_changed:
                tab_id = update.selected_tab_changed.tab_id
                tab_last_active[tab_id] = time.monotonic()
                await schedule_sort()

iterm2.run_forever(main)
