# lxml-wml

## Description

lxml-wml is a lightweight Python library for dynamically generating Wireless Markup Language (WML) documents using lxml.

The library provides element-building functions automatically generated from WML Document Type Definitions (DTDs), including complete element definitions, attributes, and type annotations based on the WML specifications.

It currently supports WML 1.1 and WML 1.3 and can be extended to support proprietary WML extensions.

## Install

Install the package using pip:

```bash
pip install lxml-wml
```

You can also build it from source. The build system is using `uv build`, so to build it, clone the package and work with it using `uv`.

## Example

Python code:
```python
from lxml import etree
from lxml_wml import WML13 as W

pages = ["News", "Weather", "Sports", "About"]

page = W.wml(
    W.card(
        *(W.p(W.a(name, href=f"#{name}")) for name in pages),
        id="menu", title="Main Menu",
    ),
    *(W.card(
        W.p(f"Welcome to {name}!"),
        W.p(W.a("Back to menu", href="#menu")),
        id=name, title=name,
    ) for name in pages),
)

print(etree.tostring(
    page, encoding="UTF-8", pretty_print=True,
    xml_declaration=True,
    doctype='<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.3//EN" "http://www.wapforum.org/DTD/wml13.dtd">',
).decode())
```

Output:
```xml
<?xml version='1.0' encoding='UTF-8'?>
<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.3//EN" "http://www.wapforum.org/DTD/wml13.dtd">
<wml>
  <card id="menu" title="Main Menu">
    <p>
      <a href="#News">News</a>
    </p>
    <p>
      <a href="#Weather">Weather</a>
    </p>
    <p>
      <a href="#Sports">Sports</a>
    </p>
    <p>
      <a href="#About">About</a>
    </p>
  </card>
  <card id="News" title="News">
    <p>Welcome to News!</p>
    <p>
      <a href="#menu">Back to menu</a>
    </p>
  </card>
  <card id="Weather" title="Weather">
    <p>Welcome to Weather!</p>
    <p>
      <a href="#menu">Back to menu</a>
    </p>
  </card>
  <card id="Sports" title="Sports">
    <p>Welcome to Sports!</p>
    <p>
      <a href="#menu">Back to menu</a>
    </p>
  </card>
  <card id="About" title="About">
    <p>Welcome to About!</p>
    <p>
      <a href="#menu">Back to menu</a>
    </p>
  </card>
</wml>
```