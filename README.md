# Sami Ahmed Digital website (static site on GitHub Pages)

Content lives in `content/`, the generator in `generator/`. On every push to `main`,
GitHub Actions runs `python generator/build_site.py` and publishes `dist/`.

Build locally: `pip install -r requirements.txt && python generator/build_site.py`

See `EDIT-GUIDE.md` (Bengali) for how to edit and publish.
