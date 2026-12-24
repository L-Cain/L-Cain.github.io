# Wikin source

Source for the game published at `/wikin`. This folder is excluded from the website build.

## Build

    cd wikin
    python3 build.py    # writes wikin.html

Copy `wikin.html` to `../../wikin/index.html` to publish it.

- `wikin/template.html`: the game
- `wikin/VERSION`: version of the next push. Last digit: +1 every push of the game.
  Middle digit: +1 per new category (last resets to 0). First digit: major changes.

## Data

- Dinosaurs: `step1.py`, `step2.py`, `step3.py` (navbox-adjusted counts), `hist.py`
- Countries: `countries/run.py` (raw counts)
- Islands: not counted yet. Run `islands_fetch.py` from inside `islands/`
- `wp.py`, `count_links.py`: Wikipedia API helpers

## Credits

`*wikitext.txt` files are from Wikipedia, under CC BY-SA 4.0.
The embedded font is Libertinus Serif, under the SIL Open Font License
(`wikin/FONT-LICENSE.txt`).
