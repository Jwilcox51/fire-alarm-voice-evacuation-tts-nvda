# Multiple Fire Alarm NVDA Add-on

Version 0.2.0, by Johnathon Wilcox.

Prototype NVDA add-on for fire alarm voice evacuation voices. Only each
system's own voice will be included, not reviewers or building noise.
Each brand is a separate voice, not blended.

## Commands

- **NVDA+Alt+S** — Simplex (sample pending)
- **NVDA+Alt+N** — Notifier (sample pending)
- **NVDA+Alt+H** — Honeywell (sample pending)
- **NVDA+Alt+E** — Siemens (sample pending)
- **NVDA+Alt+0** — stop

Goal: NVDA synthesizer driver selectable with Ctrl+Insert+S, system
voice only even if some words are missing. This is a prototype, not a
full synthesizer yet, and must never be used as a real fire alarm.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of version 0.2.0.

## Python compatibility

Compatible with current Python version used by NVDA 2026 and later: Python 3.13, 64-bit. Pure Python, no native DLLs; compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA, subject to API/testing.

