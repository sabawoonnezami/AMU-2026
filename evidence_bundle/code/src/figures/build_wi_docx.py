"""Build the Water International docx files from their markdown sources, with each table caption
on its own page, and clear document author metadata. Does not touch the title page or cover letter."""
import re, subprocess, docx
from docx.oxml import OxmlElement

base = "/workspace/amu_publication_prep/"
ref = base + "_src/research_paper_draft.docx"
jobs = [
    ("submission/WI_manuscript.md", "submission/WI_manuscript.docx"),
    ("submission/WI_manuscript_anonymised.md", "submission/WI_manuscript_anonymised.docx"),
    ("submission/WI_supplementary_material.md", "submission/WI_supplementary_material.docx"),
]
for a, b in jobs:
    subprocess.run(["pandoc", base + a, "-o", base + b, "--reference-doc=" + ref], check=True)

for f in [j[1] for j in jobs]:
    d = docx.Document(base + f)
    if "supplementary" not in f:
        found = 0
        for p in d.paragraphs:
            if re.match(r"Table [1-3]\.", p.text):
                p.paragraph_format.page_break_before = True
                p.paragraph_format.keep_with_next = True
                found += 1
        assert found == 3, found
    cp = d.core_properties
    cp.author = ""
    cp.last_modified_by = ""
    d.save(base + f)
print("WI docx rebuilt")
