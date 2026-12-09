# TVmaze API – Showreel

## Purpose
**Showreel** is a single-page web app that connects to the free [TVmaze API](https://www.tvmaze.com/api) to explore TV shows. You can browse top-rated shows, search for any show by name, see its episodes by season and its main cast, and click an actor to see the other shows they have appeared in.

![Showreel screenshot](screenshot.png)

## Files
| File | What it does |
|------|--------------|
| `index.html` | **Final version**: the full Showreel app |
| `index-v1.html` | Version 1: type a show name and get a table of its episodes |
| `index-v2.html` | Version 2: adds show details, seasons and cast |

The three files are kept on purpose to show how the project developed step by step.

## Data collection
All data comes live from the public TVmaze REST API (`https://api.tvmaze.com`). No API key is needed. The app uses JavaScript's `fetch()` to call these endpoints:

| Endpoint | Used for |
|----------|----------|
| `/shows?page=0` | Home page: top-rated shows |
| `/search/shows?q=NAME` | Search results |
| `/shows/ID` | Details of one show |
| `/shows/ID/episodes` | Episode list |
| `/shows/ID/seasons` | Season filter |
| `/shows/ID/cast` | Main cast |
| `/people/ID/castcredits?embed=show` | Other shows an actor appeared in |

## Data persistence
**Not applicable.** The app does not store anything. Every search fetches fresh data from TVmaze, so the information is always up to date and no database or account is needed. Nothing is saved between visits.

## User interaction
1. Open `index.html` in a web browser.
2. The home page shows the top-rated shows; click one to open it.
3. Or type a show name in the search box and press Enter, then pick a show from the results.
4. On a show's page, use the tabs to switch between **Episodes** and **Cast**, and the season filter to show one season.
5. Click an actor to see a pop-up of the other shows they have been in.
6. Click the logo to go back to the home page.

## Setup
No installation, dependencies or configuration needed.
1. Download or clone this folder.
2. Double-click `index.html` to open it in Chrome, Firefox, Safari or Edge.
3. An internet connection is required, because the data comes from the TVmaze API.

## Learning
- **What I learned:** I had always heard of APIs but never knew what they actually were. This project showed me first-hand: you send a request to an address (an endpoint) and get data back in JSON, which the code then turns into something on the page. I also learned why the app first turns the show name into an ID: names can be typed in different ways and several shows can share a name, while an ID is unique.
- **How the project developed:** I built it in three versions, and kept all three to show my process:
  - `index-v1.html` does the basic task: type a show name, get its ID, then get the list of episodes.
  - `index-v2.html` adds more features: show details, a season filter and the cast.
  - `index.html` ("Showreel") is a redesign to look like a streaming website, with top-rated shows on the home page, a grid of search results and a pop-up showing an actor's other shows.
- **Challenge:** I love visuals, so at times I focused more on making the website look good than on making sure it worked and that I understood the mechanisms behind it.
- **How I approached it:** I went step by step. Before using the code, I called the endpoints myself in the browser to see what the API returns, and I made sure each version worked before building the next one. I also switched from `/singlesearch/shows`, which only returns one show, to `/search/shows`, so the user can choose when several shows share a name.

## Limitations and assistance
- Needs an internet connection; if TVmaze is down, the app shows an error message.
- The home page only uses the first page of TVmaze's show index (about 250 shows) to pick the top-rated ones, not the whole catalogue.
- TVmaze limits how many requests can be made in a short time; very fast clicking could hit that limit.
- **Assistance:** I built this project with help from Claude (Anthropic's AI assistant), which helped me write and debug the code. Data provided by TVmaze (tvmaze.com), used under its free API terms.
