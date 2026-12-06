# Personal website

Plain HTML + CSS, generated from text files by `build.py`. No JavaScript.

## Editing content

Edit the YAML files in `content/` — never the HTML:

| File | Page |
|---|---|
| `content/site.yaml` | your name, top nav links, bottom social links |
| `content/home.yaml` | headshot, intro paragraphs + experience/project sections |
| `content/beliefs.yaml` | "Things I Believe" |
| `content/about.yaml` | "Who I Am" sections and photos |
| `content/runs.yaml` | "My Favorite Runs" cards |

Put photos in `images/` and reference them as `images/your-photo.jpg`.
Styling lives in `static/style.css`; page layout in `templates/`.

## Preview locally

```sh
pip install -r requirements.txt
python build.py
python -m http.server -d dist     # open http://localhost:8000
```

## Deploying (GitHub Pages)

Push to `main`, then in the repo go to Settings → Pages → Source: **GitHub Actions**.
The workflow rebuilds and redeploys on every push.
