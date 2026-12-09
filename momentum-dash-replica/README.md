# Momentum Dash Replica

## Purpose
A Chrome extension, inspired by Momentum Dash, that replaces Chrome's new tab page with a calm personal dashboard: a large clock, a greeting with your name, your main focus for the day, a small to-do list, a quote of the day, and a new background photo each day.

![Momentum Dash replica screenshot](screenshot.png)

## Files
| File | What it does |
|------|--------------|
| `manifest.json` | Tells Chrome this is an extension (Manifest V3), that it replaces the new tab page, and that it needs the `storage` permission |
| `index.html` | The structure of the new tab page |
| `style.css` | The look: layout, fonts, background, to-do panel |
| `script.js` | The logic: clock, greeting, focus, to-do list, quote, background |
| `icons/` | Extension icons (16, 48 and 128 px) |

## Data collection
- **Time and date:** from the computer's clock (JavaScript `Date`), used for the clock, the morning/afternoon/evening greeting and to reset the focus each day.
- **Background photo:** a free photo from [Lorem Picsum](https://picsum.photos/) (no API key needed). The date is used as the "seed", so the photo changes once a day. If it can't load (e.g. offline), a gradient is shown instead.
- **Quotes:** a short built-in list of public-domain quotes; one is picked per day.
- **User input:** your name, your daily focus and your to-dos, typed in by you.

## Data persistence
- Your **name**, **daily focus** (with the date it was set), **to-dos** and whether the to-do panel is open are saved with `chrome.storage.local`.
- This storage lives inside Chrome, on your own computer only. Nothing is sent to a server, and there is no account.
- **Why:** so the page remembers you each time you open a new tab. The focus is saved with its date, so it clears automatically the next day.

## User interaction
1. Open a new tab. The first time, it asks for your name.
2. Type your main focus for the day and press Enter. Tick it when it's done, or click × to clear it.
3. Click **To-do** (top right) to open the list; type a task and press Enter to add it, tick to complete, × to delete.
4. Double-click the greeting to change your name.

## Setup
No dependencies or build step.
1. Download or clone this folder.
2. Open Chrome and go to `chrome://extensions`.
3. Turn on **Developer mode** (top right).
4. Click **Load unpacked** and select the `momentum-dash-replica` folder.
5. Open a new tab. If Chrome asks whether to keep the changed new tab page, click **Keep it**.

To remove it, click **Remove** on the extension in `chrome://extensions`.

## Learning
- **What I learned:** I didn't know it could be so easy to create a Chrome extension and use it. A few ordinary files (HTML, CSS, JavaScript and a `manifest.json`) become an extension once Chrome loads them in Developer mode. The `manifest.json` tells Chrome what the extension does and which permissions it needs.
- **Challenge:** I missed the class where this project was introduced.
- **How I approached it:** I caught up using my classmate's explanations and the structure of her extension folder, then learned by doing: building the extension, loading it into Chrome and testing each feature.

## Limitations and assistance
- Not published on the Chrome Web Store; it has to be loaded manually in Developer mode.
- Only tested in Chrome (it may work in other Chromium browsers like Edge or Brave).
- No weather, search bar or settings page like the real Momentum Dash.
- The background photo needs an internet connection; offline, a gradient is shown.
- Data is stored only on this computer and is not synced across devices.
- **Assistance:** I missed the class where this project was introduced, so I used a classmate's folder structure as a reference and built the extension with help from Claude (Anthropic's AI assistant). Background photos from Lorem Picsum.
