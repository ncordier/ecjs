from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
VOID_ELEMENTS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
})


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.references = []
        self.images = []
        self.current = []
        self.tables = []
        self.errors = []
        self.language = None

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        line = self.getpos()[0]

        if tag == "html":
            self.language = attributes.get("lang")
        for attribute in ("href", "src"):
            if attribute in attributes:
                self.references.append((attributes[attribute], line))
        if tag == "img":
            self.images.append((attributes, line))
        if "aria-current" in attributes:
            self.current.append((attributes["aria-current"], attributes.get("href"), line))
        if tag == "table" and "data" in attributes.get("class", "").split():
            parent = self.stack[-1] if self.stack else (None, {}, 0)
            self.tables.append((parent[0], parent[1], line))
        if tag not in VOID_ELEMENTS:
            self.stack.append((tag, attributes, line))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_ELEMENTS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in VOID_ELEMENTS:
            return
        line = self.getpos()[0]
        if not self.stack:
            self.errors.append(f"line {line}: unexpected </{tag}>")
            return
        open_tag, _, open_line = self.stack[-1]
        if open_tag != tag:
            self.errors.append(
                f"line {line}: unexpected </{tag}>; expected </{open_tag}> "
                f"from line {open_line}"
            )
            return
        self.stack.pop()

    def close(self):
        super().close()
        for tag, _, line in self.stack:
            self.errors.append(f"line {line}: unclosed <{tag}>")


def validate_page(page):
    parser = PageParser()
    parser.feed(page.read_text(encoding="utf-8"))
    parser.close()
    errors = [f"{page.name}: {error}" for error in parser.errors]

    if parser.language != "fr":
        errors.append(f"{page.name}: expected <html lang=\"fr\">")

    for attributes, line in parser.images:
        if not attributes.get("alt", "").strip():
            errors.append(f"{page.name}: line {line}: image has no text alternative")

    if len(parser.current) != 1:
        errors.append(f"{page.name}: expected exactly one aria-current attribute")
    else:
        value, href, line = parser.current[0]
        if value != "page" or href != page.name:
            errors.append(
                f"{page.name}: line {line}: aria-current must identify {page.name}"
            )

    for parent_tag, parent_attributes, line in parser.tables:
        classes = parent_attributes.get("class", "").split()
        if parent_tag != "div" or "table-scroll" not in classes:
            errors.append(f"{page.name}: line {line}: data table needs a table-scroll wrapper")
        elif (
            parent_attributes.get("role") != "region"
            or parent_attributes.get("tabindex") != "0"
            or not parent_attributes.get("aria-label", "").strip()
        ):
            errors.append(
                f"{page.name}: line {line}: table wrapper must be a named, focusable region"
            )

    for reference, line in parser.references:
        parts = urlsplit(reference)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        target = (page.parent / unquote(parts.path)).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            errors.append(f"{page.name}: line {line}: local reference leaves the site: {reference}")
            continue
        if not target.is_file():
            errors.append(f"{page.name}: line {line}: missing local reference: {reference}")

    return errors


def main():
    pages = sorted(ROOT.glob("*.htm"))
    if not pages:
        print("No current HTML pages found", file=sys.stderr)
        return 1

    errors = []
    for page in pages:
        errors.extend(validate_page(page))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(f"Validated {len(pages)} current pages: markup, references, images, navigation and tables OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
