"""Build the research paper and position paper docx files, keeping each figure with its caption."""
import os, subprocess
import docx

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for name in ("research_paper_draft", "position_paper_draft"):
    src = os.path.join(ROOT, "reports", "drafts", name + ".md")
    dst = os.path.join(ROOT, "reports", "drafts", name + ".docx")
    subprocess.run(["pandoc", src, "-o", dst], check=True, cwd=os.path.join(ROOT, "reports", "drafts"))
    d = docx.Document(dst)
    n = 0
    ps = d.paragraphs
    for i, p in enumerate(ps):
        if p._p.xpath(".//w:drawing"):
            p.paragraph_format.keep_with_next = True
            n += 1
            if i + 1 < len(ps) and ps[i + 1].text.startswith("Figure "):
                ps[i + 1].paragraph_format.keep_together = True
    from docx.oxml.ns import qn
    import re
    for p in ps:
        if re.match(r"Table \d+[a-z]?\. ", p.text):
            nxt = p._p.getnext()
            if nxt is not None and (nxt.tag == qn("w:tbl")):
                p.paragraph_format.keep_with_next = True
    d.save(dst)
    print(name, "figures kept with captions:", n)
