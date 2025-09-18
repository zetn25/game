# GitHub Copilot Instructions

This project uses a simple Python codebase designed for rapid prototyping and iterative development. Below are guidelines for AI coding agents to be immediately productive:

## Project Overview
- The project is contained mainly in `test.py`, which demonstrates basic Python scripting patterns.
- The architecture is straightforward: a single script file with functions and inline comments that hint at where additional logic can be inserted (e.g., `# ...existing code...`).

## Developer Workflows
- **Running the Code:** Execute with `python test.py` from the project root.
- **Debugging:** Insert print statements or use Python debuggers. Follow inline comment conventions to denote unchanged code sections.
- **Testing:** With a simple setup, manual testing is expected. Expand tests here as new modules are added.

## Conventions and Patterns
- **Code Structure:** Keep function definitions clear and concise. Maintain inline comments to mark placeholder code.
- **Merging Changes:** When updating functions in `test.py`, preserve any inline markers (e.g., `# ...existing code...`).
- **New Additions:** Extend the existing structure without refactoring completed segments unless necessary.

## Integration and Dependencies
- **External Dependencies:** Currently, there are no external packages. All functionality is self-contained.
- **Communication Patterns:** Future integrations should follow the same pattern of simple, modular function definitions documented inline.

## AI Assistance Guidelines
- Focus on project-specific details like the location and structure of `test.py` rather than generic Python advice.
- Use examples from `test.py` when suggesting code modifications.
- Provide clear, actionable instructions referencing specific code patterns or comments found in the file.

## Feedback and Iteration
- Please provide feedback on these instructions if any section is unclear or incomplete. This document will be updated to reflect evolving project practices.
