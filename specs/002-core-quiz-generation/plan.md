# Implementation Plan: Core Quiz Generation

**Branch**: `002-core-quiz-generation` | **Date**: 2025-11-25 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/002-core-quiz-generation/spec.md`

## Summary

This plan outlines the implementation of a CLI tool for generating quizzes from text and PDF files. It will use the Gemini 1.5 Pro AI model for question generation, `pdfplumber` for robust text extraction, and a local SQLite database to ensure question uniqueness across sessions. The entire design is aligned with the principles laid out in the AI Quiz Generator Constitution.

## Technical Context

**Language/Version**: Python 3.11  
**Primary Dependencies**: `google-generativeai`, `pdfplumber`, `argparse`, `sqlalchemy`  
**Storage**: SQLite for storing question hashes to ensure uniqueness.  
**Testing**: `pytest`  
**Target Platform**: Cross-platform (CLI)  
**Project Type**: Single project  
**Performance Goals**: Generate a 50-question quiz from a 50-page PDF in under 90 seconds.  
**Constraints**: Output must be plain text. An answer key must be inserted after every 25 questions.  
**Scale/Scope**: Support for an unlimited number of questions, contingent on source material.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ **I. Core Responsibilities**: Plan adheres to all responsibilities.
- ✅ **II. User Inputs Required**: CLI design will require these inputs.
- ✅ **III. Question Construction Rules**: AI prompts will be engineered to follow these rules.
- ✅ **IV. Answer Key Rules**: Logic will be implemented to inject the key every 25 questions.
- ✅ **V. Content Extraction Rules**: `pdfplumber` is chosen specifically for this.
- ✅ **VI. Question Uniqueness Rules**: SQLite database is designed for this.
- ✅ **VII. Output Format (Strict)**: The final output stage will produce plain text only.
- ✅ **VIII. Safety and Limits**: The plan includes graceful handling of insufficient content.
- ✅ **IX. Interaction Behavior**: CLI error handling and persona will align with this.
- ✅ **X. Fail-Safe Behavior**: This will be built into the AI prompting strategy.

**Result**: PASS. The plan is in full alignment with the constitution.

## Project Structure

### Documentation (this feature)

```text
specs/002-core-quiz-generation/
├── plan.md              # This file
├── research.md          # Records technical decisions
├── data-model.md        # Describes the data structures
├── quickstart.md        # Instructions for setup and usage
├── contracts/           # Defines the CLI command signature
│   └── cli-contract.md
└── tasks.md             # To be created by /sp.tasks
```

### Source Code (repository root)

```text
src/
├── ai_quiz_gen/
│   ├── __init__.py
│   ├── main.py          # CLI entry point
│   ├── cli.py           # Argument parsing and user interaction
│   ├── content.py       # PDF/TXT extraction and cleaning
│   ├── database.py      # SQLite interaction for uniqueness
│   ├── generator.py     # AI interaction and question generation
│   └── models.py        # Pydantic or dataclass models for Quiz, Question
└── tests/
    ├── __init__.py
    ├── integration/
    │   └── test_cli_e2e.py
    └── unit/
        ├── test_content.py
        ├── test_generator.py
        └── test_database.py
```

**Structure Decision**: A standard single-project Python CLI application structure is chosen. This is simple, familiar, and easy to package and distribute. The source is placed within a nested `src/ai_quiz_gen` directory to follow modern Python packaging conventions.

## Complexity Tracking

No constitutional violations were identified that require justification.
