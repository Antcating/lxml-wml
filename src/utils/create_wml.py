"""
Utility script for building the WML handlers.

Builds the Python files from DTD definitions.
"""

import keyword
from pathlib import Path

from lxml import etree

path = Path("assets/wml11.dtd")
name = path.stem

dtd = etree.DTD("assets/wml11.dtd")

output = """from typing import Literal

from lxml.builder import E
from lxml.etree import _Element
"""

for element in sorted(dtd.iterelements(), key=lambda e: e.name):
    params = []
    attrs = []

    for attribute in sorted(element.attributes(), key=lambda a: a.name):
        attribute_name = attribute.name.replace("-", "_")
        attribute_name_xml = attribute.name

        if attribute.prefix:
            # The only supported NAMESPACE is XML
            if attribute.prefix != "xml":
                raise ValueError(attribute.prefix)

            attribute_name = f"xml_{attribute_name}"
            attribute_name_xml = f"{{http://www.w3.org/XML/1998/namespace}}{attribute_name_xml}"

        if keyword.iskeyword(attribute_name):
            attribute_name += "_"

        values = attribute.values()
        hint = f"Literal[{', '.join(map(repr, values))}]" if values else "str"
        # Set param as required in Python if required in DTD
        default = "" if attribute.default == "required" else " | None = None"

        params.append(f"    {attribute_name}: {hint}{default},")
        attrs.append(f"        {attribute_name_xml!r}: {attribute_name},")

    output += f"""

def {element.name}(
    *children: str | _Element,
{chr(10).join(params)}
) -> _Element:
    attrs = {{
{chr(10).join(attrs)}
    }}
    return E({element.name!r}, {{k: v for k, v in attrs.items() if v is not None}}, *children)
"""
print(output)

compile(output, "builder.py", "exec")
Path(f"src/lxml_wml/{name}.py").write_text(output, encoding="utf-8")