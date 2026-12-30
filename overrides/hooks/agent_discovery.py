"""Generate a Markdown export of the public navigation during MkDocs builds."""
import re
from pathlib import Path
from posixpath import normpath

_pages = []
_markdown = {}
_files = None

def _abs(config, url):
    return config["site_url"].rstrip("/") + "/" + url.lstrip("./")

def on_nav(nav, config, files):
    global _files
    _pages[:] = [page for page in nav.pages if page.file.generated_by is None]
    _markdown.clear()
    _files = files

def on_page_markdown(markdown, page, config, files):
    _markdown[page.file.src_uri] = markdown
    if not page.meta.get("description"):
        # The first prose paragraph after the heading is maintained with the page.
        paragraphs = re.split(r"\n\s*\n", markdown)
        for paragraph in paragraphs:
            paragraph = paragraph.strip()
            if not paragraph or paragraph.startswith(("#", "<", "!", "-", "|", "```")):
                continue
            description = re.sub(r"!?\[([^]]+)\]\([^)]*\)", r"\1", paragraph)
            description = re.sub(r"[`*_]", "", description)
            page.meta["description"] = " ".join(description.split())
            break
    return markdown

_LINK = re.compile(r"(!?\[[^\]]*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
_ATTRS = re.compile(r"\{\s*[.#:\w][^{}\n]*\}")
_BLOCK = re.compile(r'^(\s*)(===|!!!|\?\?\?\+?)\s*([\w-]*)\s*(?:"([^"]*)")?\s*$')
_FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
# A code span: a run of backticks, up to the next run of the same length,
# not across a blank line.
_CODE_SPAN = re.compile(r"(`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)\1(?!`)", re.S)


def _in_prose(markdown, fn):
    """Applies fn to the Markdown outside fenced code blocks and code spans.

    Code must reach llms-full.txt as the page shows it: to _ATTRS,
    `${CELL_IP}`, awk's `{print $4}` and `/run/kukeon/{a,b}` look like
    attribute lists, and a link in code is not a link.
    """

    def prose(text):
        # Each code span becomes a placeholder while fn runs, so a link
        # whose text is code, [`kuke attach`](cli/kuke-attach.md), stays
        # one link.
        spans = []

        def hide(m):
            spans.append(m.group(0))
            return f"\0{len(spans) - 1}\0"

        text = fn(_CODE_SPAN.sub(hide, text))
        return re.sub(r"\0(\d+)\0", lambda m: spans[int(m.group(1))], text)

    out, lines, fence = [], [], None
    for line in markdown.split("\n"):
        if fence is not None:
            out.append(line)
            if re.fullmatch(r"\s*" + re.escape(fence[0]) + "{%d,}\\s*" % len(fence), line):
                fence = None
            continue
        m = _FENCE.match(line)
        if m:
            if lines:
                out.append(prose("\n".join(lines)))
                lines = []
            fence = m.group(1)
            out.append(line)
        else:
            lines.append(line)
    if lines:
        out.append(prose("\n".join(lines)))
    return "\n".join(out)


def _absolute_links(markdown, page, config, files):
    def repl(m):
        target = m.group(2)
        if re.match(r"^[a-z][a-z0-9+.-]*:|^//", target):
            return m.group(0)
        if target.startswith("#"):
            return m.group(1) + _abs(config, page.url) + target + m.group(3)
        if target.startswith("/"):
            return m.group(1) + _abs(config, target) + m.group(3)
        path, _, anchor = target.partition("#")
        src = normpath(str(Path(page.file.src_uri).parent / path)).lstrip("./") if path else page.file.src_uri
        file = files.get_file_from_path(src)
        url = file.url if file is not None else src
        return m.group(1) + _abs(config, url) + ("#" + anchor if anchor else "") + m.group(3)

    return _LINK.sub(repl, markdown)


def _unfold(markdown):
    """Turns Material's tabs and admonitions into plain Markdown.

    `=== "CLI"` and `!!! note "Title"` introduce a block indented by four
    spaces, which plain Markdown would read as code. Each becomes a bold
    label and its body is dedented.
    """
    out, depth = [], []
    for line in markdown.split("\n"):
        while depth and line.strip() and not line.startswith(" " * depth[-1]):
            depth.pop()
        indent = depth[-1] if depth else 0
        body = line[indent:] if indent and line.startswith(" " * indent) else line
        m = _BLOCK.match(body)
        if m:
            kind, title = m.group(3), m.group(4)
            label = title if title is not None else (kind.capitalize() if m.group(2) != "===" else "")
            if label:
                out.append(f"**{label}**")
            depth.append(indent + len(m.group(1)) + 4)
            continue
        out.append(body)
    return "\n".join(out)


def _clean(markdown, page, config, files):
    markdown = _in_prose(markdown, lambda text: _ATTRS.sub("", _absolute_links(text, page, config, files)))
    markdown = re.sub(r'^<a id="[^"]*"></a>\n', "", markdown, flags=re.M)
    markdown = _unfold(markdown)
    return markdown.strip() + "\n"


def on_post_build(config, **kwargs):
    site = Path(config["site_dir"])
    full = ["# sbsh documentation", "", f"> {config['site_description']}", ""]
    for page in _pages:
        # The landing page is HTML; its content is covered by the other pages.
        if page.is_homepage:
            continue
        source = page.file.src_uri
        if source not in _markdown:
            raise RuntimeError(f"Missing Markdown for {source}")
        full += ["---", "", f"## {page.title}", "", f"Source: {_abs(config, page.url)}", "", _clean(_markdown[source], page, config, _files), ""]
    (site / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")
