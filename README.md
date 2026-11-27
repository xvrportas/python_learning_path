# Python Learning Path

My Python study notes and practice workbooks, built while preparing for the
DataCamp **Python Developer Associate** certification.

## Contents

| Path | What it is |
| --- | --- |
| `notes.md` | The main learning workbook: concepts, examples, pitfalls and cheat sheets |
| `Practise_toolbox/` | Practice sets, each with a workbook (`*_workbook.md`) and a `set_up.py` |
| `python_exes/` | Early practice exercises |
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

The `.gitignore` file tells Git which files to leave out. Think of it as a
"do not pack" list: those files stay on your computer but never go into the
repository.

| Committed (public) | Ignored (stays local) | Why ignored |
| --- | --- | --- |
| Workbooks (`*.md`) | Solutions (`exe_*`) | So anyone can try the exercises without seeing answers |
| Setup scripts (`set_up.py`) | Data files (`*.csv`) | The setup scripts recreate them, so storing them adds no value |
| Notes, `draft.py`, README | Python cache (`__pycache__/`, `*.pyc`) | Generated automatically when Python runs |

### Mini walkthrough

1. **Create a solution file.** Create `exe_1.py` in a practice folder and
   write your answer.
2. **Check what Git sees:**

   ```bash
   git status
   ```

   `exe_1.py` does not appear. Git is ignoring it, as intended.
3. **Ask Git why a file is ignored:**

   ```bash
   git check-ignore -v Practise_toolbox/python_data_science_toolbox_practice/exe_1.py
   ```

   This prints the `.gitignore` rule that matched, e.g. `.gitignore:5:exe_*`.
4. **Commit as usual.** `git add .` followed by `git commit` only includes
   the files that are not ignored.

### Good to know

- **Ignored files are not backed up.** They live only on your machine. Keep a
  copy elsewhere if you want to keep your solutions.
- **`.gitignore` only affects untracked files.** If a file was committed
  before its rule was added, Git keeps tracking it. To stop tracking it but
  keep it on disk:

  ```bash
  git rm --cached path/to/file
  ```

- **To deliberately commit an ignored file**, force it. Use this sparingly:

  ```bash
  git add -f path/to/file
  ```
