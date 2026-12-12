# Publishing this paper on Zenodo

The repository already contains everything Zenodo needs:

- `paper/umai-paper.pdf` — the paper (main upload).
- `paper/umai-paper.md` — the source.
- `.zenodo.json` — metadata for the GitHub integration.
- `CITATION.cff` — citation metadata.
- `LICENSE` (text/data, CC BY 4.0) and `LICENSE-CODE` (code, MIT).

Before publishing, replace the author name and add an ORCID in `.zenodo.json`
and `CITATION.cff`. Zenodo strongly recommends an ORCID for every creator.

## Option A — Manual upload (recommended for a preprint)

1. Create an account at https://zenodo.org (sign in with GitHub or ORCID and verify your email).
2. Click **New upload**.
3. **Upload files**: at minimum `paper/umai-paper.pdf`. Optionally add
   `paper/umai-paper.md`, this repository as a ZIP, and the validation package.
4. **Describe the record**:
   - Title: `UMAI: A Unit Metric for Verifiable and Comprehensible AI Progress`
   - Creators: your real name + ORCID.
   - Description: paste the abstract from `paper/00-abstract.md`.
   - Keywords: AI evaluation, progress measurement, human comprehension,
     human-in-the-loop, AI governance, verification.
   - Resource type: **Publication → Preprint**.
   - Version: `0.1.0`. Language: English. License: **CC BY 4.0**.
   - Related identifier: `https://github.com/epilefelipe/UMAI`.
5. Optionally **reserve a DOI** first, then publish. Publishing mints the DOI.
6. Copy the DOI badge and add it to `README.md`.

## Option B — GitHub integration (automatic DOI per release)

1. Log in to Zenodo, open **Settings → GitHub**, and enable the toggle for
   `epilefelipe/UMAI`.
2. Create a **GitHub Release** with tag `v0.1.0` and release notes. Zenodo
   archives that snapshot and mints a DOI automatically, using `.zenodo.json`.
3. Add the DOI badge to `README.md`.

Notes:
- The GitHub integration archives the entire repository snapshot, not only the PDF.
- Zenodo keeps a **concept DOI** and issues a new version DOI for each release.
- The account login, ORCID verification, and the final publish action must be
  done by you; they are not automatable from here.

## After publishing

Add the badge to the top of `README.md`:

```markdown
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
```
