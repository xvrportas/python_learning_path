# Python Learning Path

My Python study notes and practice workbooks, built while preparing for the
DataCamp **Python Developer Associate** certification.

## Contents

| Path | What it is |
| --- | --- |
| `notes.md` | The main learning workbook: concepts, examples, pitfalls and cheat sheets |
| `Practise_toolbox/` | Practice sets, each with a workbook (`*_workbook.md`) and a `set_up.py` |
| `draft.py` | Scratch space for trying things out |
| `AGENTS.md` | Instructions for the AI tutor I study with (hints, not answers) |

## Getting started

Each practice set needs data files. They are not stored in the repo. The
`set_up.py` in each folder generates them.

1. Open a practice folder, e.g. `Practise_toolbox/python_data_science_toolbox_practice/`.
2. Run its setup script to create the CSV files:

   ```bash
   python set_up.py
   ```

3. Read the workbook (`*_workbook.md`) and solve each exercise in your own
   file, named `exe_1.py`, `exe_2.py`, and so on.

## What gets committed and what doesn't

Solutions and generated files are listed in `.gitignore`, so they stay on
your machine and never go into the repository.

| Committed (public) | Ignored (stays local) | Why ignored |
| --- | --- | --- |
| Workbooks (`*.md`) | Solutions (`exe_*`) | So anyone can try the exercises without seeing answers |
| Setup scripts (`set_up.py`) | Data files (`*.csv`) | The setup scripts recreate them |
| Notes, `draft.py`, README | Python cache (`__pycache__/`, `*.pyc`) | Generated automatically when Python runs |

> **Note:** ignored files are not backed up. Keep a copy elsewhere if you want
> to keep your solutions.
