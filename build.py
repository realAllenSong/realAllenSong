#!/usr/bin/env python3
"""Redraw the year as a waveform (assets/year-*.svg) and refresh the numbers in README.md.

Runs daily in GitHub Actions. Standard library only.
"""
import datetime, json, os, re, time, urllib.request

LOGIN = "realAllenSong"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
REPOS = {  # repo: name shown
    "ThunderTalk": "ThunderTalk", "ASMO": "ASMO", "wemute": "Wemute",
    "keel-releases": "Keel", "Spill": "Spill", "mcp-siesta": "mcp-siesta",
}
INK = {"light": ("#1f2328", "#d8432b"), "dark": ("#d1d7e0", "#ff6a4d")}


def get(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None)
    req.add_header("User-Agent", f"{LOGIN}-profile")
    if TOKEN and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {TOKEN}")
    for wait in (2, 6, None):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.read()
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)


def days():
    q = ('{user(login:"%s"){contributionsCollection{contributionCalendar{weeks{'
         'contributionDays{date contributionCount}}}}}}' % LOGIN)
    cal = json.loads(get("https://api.github.com/graphql", {"query": q}))
    weeks = cal["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]


def releases():
    out = []
    for repo, name in REPOS.items():
        page = 1
        while True:
            batch = json.loads(get(f"https://api.github.com/repos/{LOGIN}/{repo}/releases?per_page=100&page={page}"))
            out += [(r["published_at"][:10], name, r["tag_name"], r["html_url"])
                    for r in batch if not r["draft"] and r["published_at"]]
            if len(batch) < 100:
                break
            page += 1
    return sorted(out, reverse=True)


def wave(data, shipped, ink, red):
    W, H, mid = 840, 132, 66
    step = W / len(data)
    top = max(n for _, n in data) ** 0.5 or 1
    bars = {ink: [], red: []}
    for i, (day, n) in enumerate(data):
        h = 1 + (n ** 0.5 / top) * (mid - 3)
        bars[red if day in shipped else ink].append(f"M{(i + .5) * step:.2f} {mid - h:.1f}V{mid + h:.1f}")
    paths = "".join(f'<path d="{"".join(p)}" stroke="{c}"/>' for c, p in bars.items())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            '<style>@media (prefers-reduced-motion:no-preference){#r{transform-origin:0 0;'
            'animation:r 1.8s cubic-bezier(.3,0,.2,1) both}}@keyframes r{from{transform:scaleX(0)}}</style>'
            f'<clipPath id="c"><rect id="r" width="{W}" height="{H}"/></clipPath>'
            f'<g clip-path="url(#c)" fill="none" stroke-width="{step * .62:.2f}" stroke-linecap="round">{paths}</g></svg>\n')


def fill(text, tag, body):
    return re.sub(rf"(<!-- {tag} -->).*?(<!-- /{tag} -->)", lambda m: f"{m[1]}{body}{m[2]}", text, flags=re.S)


def nice(day):
    d = datetime.date.fromisoformat(day)
    return f"{d:%b} {d.day}"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    readme = os.path.join(here, "README.md")
    with open(readme, encoding="utf-8") as f:
        text = f.read()
    rel, data = releases(), days()  # a failure here stops the run before anything is written
    newest = {}
    for r in rel:
        newest.setdefault(r[1], r)
    recent = ", ".join(f'<a href="{u}">{n} {t.lstrip("v")}</a> ({nice(d)})'
                       for d, n, t, u in sorted(newest.values(), reverse=True)[:3])
    shipped = {r[0] for r in rel}
    text = fill(text, "recent", recent)
    text = fill(text, "days", str(sum(1 for d, _ in data if d in shipped)))
    for theme, (ink, red) in INK.items():
        with open(os.path.join(here, "assets", f"year-{theme}.svg"), "w") as f:
            f.write(wave(data, shipped, ink, red))
    with open(readme, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
