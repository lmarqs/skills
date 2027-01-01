#!/usr/bin/env python3
"""Build the website from the recorded runs: a home page and one page per skill.

Usage: showcase_build.py <output-dir>
"""
import html
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
REPO = "https://github.com/lmarqs/skills"
esc = html.escape

CSS = """
:root { --bg: #f6f5f1; --surface: #fff; --ink: #1c1b19; --muted: #66635c; --rule: #dcd9d1; --accent: #1d5fa8;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
@media (prefers-color-scheme: dark) { :root { --bg: #161614; --surface: #1f1f1c; --ink: #ecebe6; --muted: #a3a097;
  --rule: #36352f; --accent: #7db3ee; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }
main { max-width: 1180px; margin: 0 auto; padding: 40px 20px 80px; }
a { color: var(--accent); }
h1 { font-size: 30px; line-height: 1.2; margin: 0 0 12px; text-wrap: balance; }
h2 { font-size: 21px; margin: 0 0 6px; }
.crumb, .meta { font: 13px/1.5 var(--mono); color: var(--muted); margin: 0 0 10px; }
.lede { max-width: 72ch; margin: 0 0 12px; }
.limits { max-width: 72ch; color: var(--muted); font-size: 14.5px; }
pre.install { display: inline-block; margin: 4px 0 0; padding: 8px 12px; background: var(--surface); border: 1px solid var(--rule);
  border-radius: 6px; font: 13.5px/1.5 var(--mono); }
.toc { margin: 28px 0 0; padding: 0; list-style: none; columns: 2; }
.toc li { margin: 0 0 4px; }
.case { margin-top: 56px; padding-top: 24px; border-top: 1px solid var(--rule); }
.reader { max-width: 90ch; margin: 0 0 16px; color: var(--muted); font-size: 14.5px; }
.reader strong { color: var(--ink); font-weight: 600; }
.pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; align-items: start; }
.pane { background: var(--surface); border: 1px solid var(--rule); border-radius: 8px; min-width: 0; }
.pane-h { margin: 0; padding: 9px 16px; border-bottom: 1px solid var(--rule); font: 500 12px/1.4 var(--mono);
  letter-spacing: .04em; text-transform: uppercase; color: var(--muted); display: flex; justify-content: space-between; gap: 12px; }
.tabs { display: flex; flex-wrap: wrap; border-bottom: 1px solid var(--rule); }
.tabs label { padding: 9px 14px; font: 500 12px/1.4 var(--mono); letter-spacing: .04em; text-transform: uppercase;
  color: var(--muted); cursor: pointer; border-bottom: 2px solid transparent; margin-bottom: -1px; }
.tabs label.plain { margin-left: auto; }
.pane input { position: absolute; opacity: 0; pointer-events: none; }
.pane .out { display: none; }
.pane input:focus-visible + .tabs { outline: 2px solid var(--accent); outline-offset: -2px; }
.words { padding: 8px 16px 0; font: 12px/1.4 var(--mono); color: var(--muted); }
.doc { padding: 14px 16px 16px; font-size: 15px; overflow-wrap: anywhere; }
.doc p, .doc ul, .doc ol, .doc pre, .doc blockquote, .doc table { margin: 0 0 10px; }
.doc > :last-child { margin-bottom: 0; }
.doc ul, .doc ol { padding-left: 20px; }
.doc li + li { margin-top: 4px; }
.doc .h { font-weight: 650; margin-top: 14px; } .doc .h1 { font-size: 19px; margin-top: 0; } .doc .h2 { font-size: 16px; }
.doc pre { font: 12.5px/1.5 var(--mono); background: color-mix(in srgb, var(--ink) 6%, transparent); padding: 8px 10px;
  border-radius: 6px; white-space: pre-wrap; }
.doc code { font: 0.9em var(--mono); }
.doc blockquote { padding-left: 12px; border-left: 3px solid var(--rule); color: var(--muted); }
.doc table { border-collapse: collapse; font-size: 14px; } .doc td { border: 1px solid var(--rule); padding: 4px 8px; vertical-align: top; }
.skills { list-style: none; padding: 0; margin: 28px 0 0; display: grid; gap: 12px; }
.skills li { background: var(--surface); border: 1px solid var(--rule); border-radius: 8px; padding: 14px 16px; }
.skills p { margin: 4px 0 0; color: var(--muted); font-size: 14.5px; max-width: 90ch; }
.skills .none { font: 12px/1.4 var(--mono); }
@media (max-width: 860px) { .pair { grid-template-columns: 1fr; } .toc { columns: 1; } }
"""


def inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?!\w)", r"<em>\1</em>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r"<u>\1</u>", s)


BLOCK = r"(```|#{1,4} |\s*([-*]|\d+\.) |>|\|)"


def markdown(text):
    """The subset the recorded texts use: headings, lists, quotes, tables, fenced code, paragraphs."""
    out, lines, i = [], text.rstrip("\n").split("\n"), 0
    while i < len(lines):
        ln, j = lines[i], i + 1
        if ln.startswith("```"):
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>" + esc("\n".join(lines[i + 1:j])) + "</pre>")
            j += 1
        elif re.match(r"#{1,4} ", ln):
            n = len(ln) - len(ln.lstrip("#"))
            out.append(f'<p class="h h{n}">{inline(ln[n + 1:])}</p>')
        elif re.match(r"\s*([-*]|\d+\.) ", ln):
            tag, items, j = ("ol" if re.match(r"\s*\d+\. ", ln) else "ul"), [], i
            while j < len(lines) and (re.match(r"\s*([-*]|\d+\.) ", lines[j]) or (lines[j].startswith("  ") and lines[j].strip())):
                if re.match(r"\s*([-*]|\d+\.) ", lines[j]):
                    items.append(re.sub(r"^\s*([-*]|\d+\.) ", "", lines[j]))
                else:
                    items[-1] += " " + lines[j].strip()
                j += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        elif ln.startswith(">"):
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            out.append("<blockquote>" + inline(" ".join(x.lstrip("> ") for x in lines[i:j])) + "</blockquote>")
        elif ln.startswith("|"):
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [r.strip("|").split("|") for r in lines[i:j] if not re.match(r"\|[\s:|-]+\|?$", r)]
            out.append("<table>" + "".join("<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
        elif ln.strip():
            while j < len(lines) and lines[j].strip() and not re.match(BLOCK, lines[j]):
                j += 1
            # Short lines in a row are a letterhead or a signature, which keeps its line breaks.
            joiner = "<br>" if j - i > 1 and all(len(x) < 60 for x in lines[i:j - 1]) else " "
            out.append("<p>" + joiner.join(inline(x) for x in lines[i:j]) + "</p>")
        i = j
    return "\n".join(out)


def words(text):
    return len(text.split())


def page(title, body):
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{esc(title)}</title>\n'
            f"<style>{CSS}</style>\n</head>\n<body>\n<main>\n{body}\n</main>\n</body>\n</html>\n")


def case_html(number, case, runs, config):
    context = (case / "context.md").read_text(encoding="utf-8")
    kind = re.search(r"Kind of text: (.*)", context).group(1)
    reader = re.search(r"Reader: (.*)", context).group(1)
    source = (case / "input.md").read_text(encoding="utf-8")
    outputs = [(f"Run {n}", "", (runs / f"run-{n}.md")) for n in (1, 2, 3)] + [("Without the skill", " plain", runs / "without-skill.md")]
    cid = f"c{number}"
    radios, labels, panels = [], [], []
    for k, (label, cls, path) in enumerate(outputs):
        text = path.read_text(encoding="utf-8")
        radios.append(f'<input type="radio" name="{cid}" id="{cid}-{k}"{" checked" if k == 0 else ""}>')
        labels.append(f'<label for="{cid}-{k}" class="l{k}{cls}">{label}</label>')
        panels.append(f'<div class="out o{k}"><p class="words">{words(text)} words</p><div class="doc">{markdown(text)}</div></div>')
    return (f'<section class="case" id="{cid}">\n<h2>{number}. {esc(kind)}</h2>\n'
            f'<p class="reader"><strong>Reader.</strong> {inline(reader)}</p>\n<div class="pair">\n'
            f'<div class="pane"><p class="pane-h"><span>{esc(config["input_label"])}</span><span>{words(source)} words</span></p>'
            f'<div class="doc">{markdown(source)}</div></div>\n'
            f'<div class="pane">{"".join(radios)}<div class="tabs">{"".join(labels)}</div>{"".join(panels)}</div>\n</div>\n</section>'), kind


def skill_page(skill, description, showcase):
    config = json.loads((showcase / "showcase.json").read_text(encoding="utf-8"))
    record = json.loads((showcase / "runs" / "record.json").read_text(encoding="utf-8"))
    sections, toc = [], []
    for number, case in enumerate(sorted((showcase / "cases").iterdir()), 1):
        section, kind = case_html(number, case, showcase / "runs" / case.name, config)
        sections.append(section)
        toc.append(f'<li><a href="#c{number}">{esc(kind)}</a></li>')
    tab_css = "".join(f"#c{n}-{k}:checked ~ .tabs .l{k} {{ color: var(--ink); border-bottom-color: var(--accent); }} "
                      f"#c{n}-{k}:checked ~ .o{k} {{ display: block; }}\n" for n in range(1, len(sections) + 1) for k in range(4))
    body = f"""<style>{tab_css}</style>
<p class="crumb"><a href="index.html">Skills</a> / {esc(skill)}</p>
<h1>{esc(skill)}: {len(sections)} cases, each run three times</h1>
<p class="lede">{esc(description.split(". ")[0])}.</p>
<p class="lede">{esc(config["intro"])} Each run is a separate worker whose whole context is the skill's files and the case:
no tools, no settings, no other instructions. A fourth worker gets the same case without the skill, for comparison.</p>
<p class="limits">Recorded on {esc(record["date"])} with <code>{esc(record["model"])}</code>, from the skill at commit
<a href="{REPO}/commit/{esc(record["skill_commit"])}">{esc(record["skill_commit"])}</a>. The cases are invented, and no output was
edited. Three runs show how much the result varies; they do not show how the skill does on other kinds of input or with another model.</p>
<pre class="install">npx skills@latest add lmarqs/skills</pre>
<ol class="toc">{"".join(toc)}</ol>
{"".join(sections)}"""
    return page(f"{skill}: recorded runs", body)


def main():
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    items = []
    for skill_dir in sorted((ROOT / "skills").iterdir()):
        front = yaml.safe_load((skill_dir / "SKILL.md").read_text(encoding="utf-8").split("---")[1])
        description = " ".join(str(front["description"]).split())
        showcase = ROOT / "workspaces" / skill_dir.name / "showcase"
        if (showcase / "runs" / "record.json").exists():
            (out / f"{skill_dir.name}.html").write_text(skill_page(skill_dir.name, description, showcase), encoding="utf-8")
            title = f'<a href="{skill_dir.name}.html">{esc(skill_dir.name)}</a>'
            note = ""
        else:
            title = esc(skill_dir.name)
            note = '<p class="none">No recorded runs yet.</p>'
        items.append(f"<li><strong>{title}</strong><p>{esc(description.split('. ')[0])}.</p>{note}</li>")
    body = f"""<p class="crumb"><a href="{REPO}">lmarqs/skills</a></p>
<h1>What each skill produces</h1>
<p class="lede">A skill's description says what it is for. These pages show what an agent produces with it: each case is run three
times by workers that see only the skill and the case, and every output is shown as it came back.</p>
<pre class="install">npx skills@latest add lmarqs/skills</pre>
<ul class="skills">{"".join(items)}</ul>"""
    (out / "index.html").write_text(page("lmarqs/skills: what each skill produces", body), encoding="utf-8")
    print(f"built {len(list(out.glob('*.html')))} pages in {out}")


if __name__ == "__main__":
    main()
