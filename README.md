# multipassworks.com

Static company website for Multipass Works LLC. Keep it generic: a digital media and
software company. Never name brands or content sources here.

- The top-level `*.html`, `favicon.svg` and `assets/` are the published site.
- `_source/pages/*.html` hold each page's body (title, description, `---`, body);
  `_source/gen.py` wraps them in the shared header and footer:
  `python3 _source/gen.py . _source/pages`
- DNS is at Porkbun. Never change the MX or TXT records (Google Workspace email).
