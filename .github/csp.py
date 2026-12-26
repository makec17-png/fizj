"""Zamienia script-src 'unsafe-inline' na skróty SHA-256 skryptów. Uruchamiane przy wdrożeniu, pliki w repo zostają bez zmian."""
import base64, glob, hashlib, re

for path in glob.glob("*.html"):
    html = open(path, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    if "script-src 'unsafe-inline'" not in html:
        continue
    scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
    hashes = " ".join("'sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() + "'" for s in scripts)
    assert hashes, path
    open(path, "w", encoding="utf-8", newline="").write(html.replace("script-src 'unsafe-inline'", "script-src " + hashes, 1))
    print(path, len(scripts))
