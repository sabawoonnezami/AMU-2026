# Next steps for the author

AMU-2026, author-review version, 30 December 2026. This guide sets out, in order, how to finish the two papers without assistance. Nothing below has been sent, deposited or submitted.

The two papers are:

- Research paper: `reports/drafts/research_paper_draft.md` (Word copy: `reports/drafts/research_paper_draft.docx`)
- Position paper: `reports/drafts/position_paper_draft.md` (Word copy: `reports/drafts/position_paper_draft.docx`)
- Two-page brief: `evidence_bundle/AMU-2026_research_brief.pdf`

## 1. Read both papers and make your edits

1. Read the research paper and the position paper in full, in the Word copies or the markdown files.
2. Note every change you want: wording, emphasis, anything to add or remove.
3. Make the edits in the markdown files (`reports/drafts/research_paper_draft.md` and `reports/drafts/position_paper_draft.md`). The Word copies are generated from them, so rebuild the Word copies afterwards (see "Rebuilding the documents" below).
4. Keep British spelling (for example "analyse", "organisation", "favour") and the dignified, diplomatic tone.
5. After editing, rerun the checks below. They confirm that the figures in the papers still match the data.

The full research paper is kept as it is for your review and for Dr Radean's comments. It is longer than *Water International* allows; step 3 explains how to shorten it for submission.

## 2. Send the short email to Dr Marius Radean (Essex)

Send Dr Radean a short email asking for his comments on the two papers and for his permission to acknowledge him by name. Attach the two-page brief (`evidence_bundle/AMU-2026_research_brief.pdf`). You may also attach the two Word copies if you wish him to read the full papers.

A suggested text:

> Dear Dr Radean,
>
> I hope you are well. I have completed two papers on Afghanistan's share of the Amu Darya: a neutral research paper and a companion position paper. I attach a two-page brief summarising the work.
>
> I would be very grateful for any comments you may have on the papers. I would also like to ask whether you would permit me to acknowledge you by name.
>
> With kind regards,
> Sabawoon Nezami

Wait for his reply before going on to step 3.

## 3. Only after his reply: licence, Zenodo DOI and submission

1. **Choose a licence.** The suggested choice is CC BY 4.0 for the text and derived data, and MIT for the code. Check `evidence_bundle/LICENCE_CHECK.md` first, because some source data cannot be redistributed.
2. **Create a Zenodo DOI through a GitHub release.** Link the GitHub repository `sabawoonnezami/AMU-2026` to your Zenodo account, then publish a release on GitHub. Zenodo archives that release and issues a DOI. Add the DOI to the papers where the placeholders now stand (for example in the position paper's data note and reference for Nezami, 2026b).
3. **Submit to *Water International*.** Before submission, move about 4,000 words from the research paper to Supplementary Material, following the trim plan in `reports/audit/RED_TEAM_REVIEW_FINAL.md`, Section 5. In summary, that plan:
   - replaces the highlights and the structured abstract with a short unstructured *Water International* abstract (a draft is in `reports/drafts/submission_notes.md`);
   - moves the detailed technical audits in §3 and §4.1–4.3 to Supplementary Material;
   - condenses §4.7–§4.10 into one shorter subsection;
   - moves Appendices A and B to Supplementary Material;
   - tightens repeated passages in §3, §4.6, §4.11 and §7.

   If you would rather keep the full hydrological detail in the main text, *Journal of Hydrology: Regional Studies* has no strict main-text word limit; its abstract limit is 225 words.

## Rerunning the checks

Run these commands from the repository folder:

```bash
/workspace/gee-venv/bin/python src/bundle_arithmetic_checks.py
/workspace/gee-venv/bin/python src/audit_recompute.py
```

The first should end with no mismatches. The second writes `reports/audit/audit_numbers_checked.csv` and should report 0 mismatches. If only `python3` is available, it can be used instead, provided pandas is installed.

## Rebuilding the documents

Word copies of the papers (needs pandoc):

```bash
pandoc reports/drafts/research_paper_draft.md -o reports/drafts/research_paper_draft.docx
pandoc reports/drafts/position_paper_draft.md -o reports/drafts/position_paper_draft.docx
```

Evidence bundle, including the two-page brief (`evidence_bundle/AMU-2026_research_brief.pdf`) and both zip archives:

```bash
/workspace/amu_bundle_venv/bin/python src/build_evidence_bundle.py
```

The build also runs the arithmetic checks, scans the bundle for secrets and checks for US spellings. If you want the commit reference printed in the bundle documents to be the commit that contains the build itself, commit your edits first and then rebuild and commit the bundle again.

To save your changes:

```bash
git add -A
git commit -m "Author edits"
git push origin main
```

`notes/` and `data/processed/r1/r1_boundaries.geojson` are excluded by `.gitignore`, as are raw GRDC data and large raw files.
