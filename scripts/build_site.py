"""Assemble the GitHub Pages site: copy html/ pages into _site/ and generate index pages."""
import html, pathlib, re, shutil, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "html", ROOT / "_site"


def meta(page):
    text = page.read_text(encoding="utf-8", errors="replace")
    title = re.search(r"<title>(.*?)</title>", text, re.S)
    desc = re.search(r"<meta\s+name=['\"]description['\"]\s+content=['\"](.*?)['\"]", text, re.S)
    date = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(page.parent)],
                          cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return {
        "slug": page.parent.name,
        "title": html.unescape(title.group(1).strip()) if title else page.parent.name,
        "desc": html.unescape(desc.group(1).strip()) if desc else "",
        "date": date,
    }


def render(pages, prefix):
    items = "".join(
        f"<a class='item' href='{prefix}{p['slug']}/'><b>{html.escape(p['title'])}</b>"
        f"<span>{html.escape(p['desc'])}</span><small>{p['date']} · {p['slug']}</small></a>"
        for p in pages)
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Chores of qiansc</title>
<style>body{{margin:0;background:#12141a;color:#e3e5eb;font:15px/1.6 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif}}
main{{max-width:860px;margin:auto;padding:48px 24px}}h1{{margin:0 0 4px}}p{{color:#9aa1b1;margin:0 0 28px}}
.item{{display:block;background:#1a1d25;border:1px solid #242833;border-radius:12px;padding:16px 18px;margin:12px 0;color:inherit;text-decoration:none}}
.item:hover{{border-color:#5b9dff}}.item b{{display:block;font-size:17px;color:#fff}}.item span{{display:block;color:#b3b8c5}}.item small{{color:#6f7686}}</style>
</head><body><main><h1>Chores of qiansc</h1><p>共 {len(pages)} 个页面</p>{items}</main></body></html>"""


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(SRC, OUT / "html")
    pages = sorted((meta(p) for p in SRC.glob("*/index.html")), key=lambda p: (p["date"], p["slug"]), reverse=True)
    (OUT / "index.html").write_text(render(pages, "html/"), encoding="utf-8")
    (OUT / "html" / "index.html").write_text(render(pages, ""), encoding="utf-8")
    (OUT / ".nojekyll").touch()
    print(f"built {len(pages)} page(s) into {OUT}")


if __name__ == "__main__":
    main()
