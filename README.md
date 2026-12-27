# KimsCode Docs

One documentation site for every KimsCode Studio plugin, built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) and hosted on Cloudflare Pages. Bugs and questions for any plugin go in this repo's issues.

## Layout

| Path | What's in it |
|---|---|
| `mkdocs.yml` | Site settings, theme, menu order |
| `docs/index.md` | Home page |
| `docs/<plugin>/` | One folder per plugin: `index.md`, one page per feature, `faq.md`, `changelog.md`, `media/` |
| `docs/assets/brand/` | Logo mark, favicon, banner |
| `docs/stylesheets/brand.css` | Studio colors and the video frame |
| `tools/youtube_links.py` | Fills the video markers from the YouTube channel |

## Preview locally

```
python -m pip install -r requirements.txt
python -m mkdocs serve
```

Then open http://127.0.0.1:8000. Pages reload on save.

## Adding a plugin

1. Make `docs/<plugin>/` with an `index.md` and its pages.
2. Add it to `nav` in `mkdocs.yml` and a card on `docs/index.md`.
3. Point the plugin's `.uplugin` `DocsURL` at its page on the site.

## Videos

Every page has a marker where its video goes:

```
<!-- video: MC_Joystick_Tut_1 -->
<!-- /video -->
```

1. Name each video file after its marker: `MC_Joystick_Tut_1.mp4`. A second video for the same page is `_Tut_2` with its own marker.
2. Drag the batch into YouTube Studio and set them to **Unlisted**. YouTube uses the file name as the title, so leave it.
3. Run `python tools/youtube_links.py`. It reads the channel's uploads, matches titles to markers and writes the embeds. `--dry-run` shows what it would do, `--list` lists the channel's videos and their privacy. It warns about videos still set to Private.
4. Commit and push. Cloudflare rebuilds the site.

Renaming a video in YouTube Studio breaks the match, so keep the titles as the file names.

### One-time setup for the script

The script reads the channel with read-only access, so it needs a Google sign-in once:

1. In [Google Cloud Console](https://console.cloud.google.com/), create a project and enable **YouTube Data API v3**.
2. Set up the OAuth consent screen (External, testing mode is fine) and add your Google account as a test user.
3. Create an OAuth client ID of type **Desktop app** and download it as `tools/client_secret.json`.
4. `python -m pip install -r tools/requirements.txt`, then run the script. A browser opens once to sign in; the token is saved in `tools/.youtube_token.json`.

Both files are in `.gitignore`. Never commit them.

## Cloudflare Pages

Connect this repo in Cloudflare Pages with:

| Setting | Value |
|---|---|
| Framework preset | None |
| Build command | `pip install -r requirements.txt && mkdocs build` |
| Build output directory | `site` |
| Environment variable | `PYTHON_VERSION` = `3.12` |

Every push to `main` deploys.
