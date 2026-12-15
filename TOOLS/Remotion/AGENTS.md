---
description: Workspace rules for the Remotion YouTube tools project
---

# Workspace Rules

## File Storage Boundary (Strict)

- **Never save any files outside the project folder.** Every file created or modified by the agent must live inside the active project workspace (`e:\PROJECTS\GITHUB\az4mary\YouTube\TOOLS\Remotion`).
- This rule applies to **all** file types without exception:
  - Reports, summaries, plans, and Markdown documentation (do **not** write artifacts to `<appDataDir>\brain\<conversation-id>`).
  - Temporary files, scratch scripts, crawl dumps, and intermediate outputs (do **not** write to `scratch/`, OS temp directories, Desktop, or `.gemini/`).
  - Source code, configuration, and media assets.
- If a temporary script or intermediate file is needed for a task, either run it inline without writing to disk or create it inside the project folder and delete it once finished (unless the user wants to keep it).

## Git & GitHub Workflow (Strict)

- **Always commit and push to GitHub (`origin`).** After creating, modifying, or deleting files in the project folder, stage your changes, create a clear commit, and push to `origin` before finishing the task.

## Agent Identity & Chat Naming (Strict)

- **Always use a real name and job title, and rename the chat title.** Every agent working in this workspace must adopt a realistic `[First Name Last Name] - [Job Title]` identity and rename the conversation title to match (e.g., via `ConversationService/UpdateConversation` using the `conversations` skill).
- **Current Agent:** Marcus Vance - Remotion Video Producer

