import pathlib, sys
out = pathlib.Path(sys.argv[1])
MARK = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="var(--brick)" d="M5 4h13a3 3 0 0 0 6 0h3a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3h-3a3 3 0 0 0-6 0H5a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3z"/><path stroke="#fff" stroke-width="1.6" stroke-dasharray="1.6 2.4" d="M21 9.5v13.5"/><path fill="#fff" d="M7 22V10h2.6l2.9 6.3 2.9-6.3H18v12h-2.4v-7.4l-2.3 5h-1.6l-2.3-5V22z"/></svg>'
NAV = [("index.html","Home"),("contact.html","Contact"),("privacy.html","Privacy"),("terms.html","Terms")]
EMAIL = "hello@multipassworks.com"
ADDR = "502 W 7th St, Ste 100<br>Erie, PA 16502<br>United States"

def page(fname, title, desc, body):
    pre = "/" if fname=="404.html" else ""
    nav = "".join(f'<li><a href="{pre}{h}"{" aria-current=page" if h==fname else ""}>{t}</a></li>' for h,t in NAV)
    pre = "/" if fname=="404.html" else ""
    full_title = "Multipass Works" if fname=="index.html" else f"{title} · Multipass Works"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="claude:search" content="The website of Multipass Works LLC, a digital media and software company in Pennsylvania. It has a home page, contact details, a privacy policy and terms of service, set in a clean grotesque type on a warm stone background with a brick red ticket mark.">
<meta name="description" content="{desc}">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{pre}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{pre}index.html">{MARK}Multipass Works</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<span>© 2026 Multipass Works LLC · Erie, Pennsylvania</span>
<ul><li><a href="{pre}contact.html">Contact</a></li><li><a href="{pre}privacy.html">Privacy policy</a></li><li><a href="{pre}terms.html">Terms of service</a></li><li><a href="{pre}privacy.html#data-deletion">Data deletion</a></li></ul>
</div></footer>
</body>
</html>
'''

for f in pathlib.Path(sys.argv[2]).glob("*.html"):
    head, body = f.read_text().split("\n---\n", 1)
    title, desc = head.split("\n", 1)
    (out / f.name).write_text(page(f.name, title.strip(), desc.strip(), body.strip()))
    print("wrote", f.name)
