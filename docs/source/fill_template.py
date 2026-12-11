"""Fill {{T:<title>}} placeholders in the template with tables from tables.md."""
import re
import sys

tables_md, template, out = sys.argv[1:4]
allow_missing = "--allow-missing" in sys.argv[4:]
blocks, title, buf = {}, None, []
for line in open(tables_md).read().splitlines():
    if line.startswith("#### "):
        if title:
            blocks[title] = buf
        title, buf = line[5:].strip(), []
    elif title and not line.startswith("`"):
        buf.append(line)
if title:
    blocks[title] = buf

text = open(template).read()
missing = []


def repl(m):
    t = m.group(1).strip()
    if t not in blocks:
        # {{T:prefix...}} matches the first table whose title starts with the prefix
        hits = [k for k in blocks if t.endswith("...") and k.startswith(t[:-3])]
        if not hits:
            missing.append(t)
            return "*(pending: the main run is still running)*" if allow_missing else m.group(0)
        t = hits[0]
    body = "\n".join(blocks[t]).strip()
    caption = t.split(": ", 1)[1] if ": " in t else t
    return f"**{caption[0].upper() + caption[1:]}**\n\n{body}"


text = re.sub(r"\{\{T:(.+?)\}\}", repl, text)


def include(m):
    # {{FILE:path}} inserts a markdown file verbatim, headings demoted by two levels
    body = open(m.group(1).strip()).read()
    return re.sub(r"^(#{1,4}) ", lambda h: "#" * (len(h.group(1)) + 2) + " ", body, flags=re.M).strip()


text = re.sub(r"\{\{FILE:(.+?)\}\}", include, text)
if allow_missing:
    text = re.sub(r"\[\[[A-Z_]+\]\]", "*(pending: the main run is still running)*", text)
    print(f"{len(missing)} tables pending")
elif missing:
    sys.exit(f"missing tables: {missing}")
open(out, "w").write(text)
n_tables = len(re.findall(r"^\|:?-", text, flags=re.M))
print(f"wrote {out}; tables in document: {n_tables}")
