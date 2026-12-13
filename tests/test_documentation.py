"""Regression checks for local documentation links and static SVG safety."""

import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_markdown_links(self):
        for path in [*ROOT.glob("*.md"), *ROOT.glob("docs/**/*.md")]:
            source=path.read_text(encoding="utf-8")
            self.assertNotRegex(source,r"(?m)^(?:~~~|\x60\x60\x60)mermaid\s*$")
            for target in re.findall(r"\]\(([^)]+)\)",source):
                if target.startswith(("https:","http:","#")):
                    continue
                with self.subTest(path=str(path),target=target):
                    self.assertTrue((path.parent/target.split("#",1)[0]).exists())

    def test_svg_xml(self):
        files=list(ROOT.glob("docs/assets/*.svg"))
        self.assertGreaterEqual(len(files),12)
        for file in files:
            with self.subTest(file=file.name):
                root=ElementTree.parse(file).getroot()
                self.assertTrue(root.tag.endswith("}svg"))
                self.assertIsNotNone(root.get("viewBox"))
                for node in root.iter():
                    self.assertNotIn(node.tag.rsplit("}",1)[-1],{"script","foreignObject"})
                    for key,value in node.attrib.items():
                        self.assertFalse(key.lower().startswith("on"))
                        if key.endswith("href"):
                            self.assertFalse(value.startswith(("http:","https:","javascript:")))


if __name__=="__main__":
    unittest.main()
