#!/usr/bin/env python3
"""MRU Tabs - Sort iTerm2 tabs by last active time.

- Records the last active time each time a tab is selected.
- Sorts tabs so the most recently used tab is on the right.
- Sorting is debounced (5 seconds) to avoid interfering with rapid tab switching.
- Tabs that have not been selected since the script started are treated as
  timestamp 0 and stay on the left.
- Place in AutoLaunch to run automatically on iTerm2 startup.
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
