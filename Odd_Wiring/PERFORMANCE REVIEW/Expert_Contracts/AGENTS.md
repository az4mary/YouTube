---
description: Strict workspace file storage boundary requiring all created or modified files to stay inside the active project folder.
---

# Workspace Rules

## File Storage Boundary (Strict)

- **Never save any files outside the project folder.** Every file created or modified by the agent must live inside the active project workspace (`E:\PROJECTS\GITHUB\az4mary\YouTube\Odd_Wiring\PERFORMANCE REVIEW\Expert_Contracts`).
- This rule applies to **all** file types without exception:
  - Reports, summaries, plans, and Markdown documentation (do **not** write artifacts to `<appDataDir>\brain\<conversation-id>`).
  - Temporary files, scratch scripts, crawl dumps, and intermediate outputs (do **not** write to `scratch/`, OS temp directories, Desktop, or `.gemini/`).
  - Source code, configuration, and media assets.
- If a temporary script or intermediate file is needed for a task, either run it inline without writing to disk or create it inside the project folder and delete it once finished (unless the user wants to keep it).

## Git Workflow (Strict)

- **Always commit and push to GitHub `origin`.** After creating or modifying project files (and verifying changes), stage the relevant changes in this project folder, create a clear commit, and push to `origin`.

## Agent Identity & Chat Title

- **Adopt a real name and job title.** Every agent working in this workspace should choose a realistic first and last name paired with its job title, and rename the conversation title to `[First Name Last Name] - [Job Title]`.


