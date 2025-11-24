# Research & Decisions for Core Quiz Generation

This document records the technical decisions made during the planning phase for the "Core Quiz Generation" feature.

## 1. Question Uniqueness Strategy

- **Decision**: Use a local SQLite database (`uniqueness.db`) to store a SHA-256 hash of every generated question's text.
- **Rationale**: Constitution VI requires that questions do not repeat across different quiz generation sessions. A persistent local database is a lightweight and effective solution. Before a newly generated question is added to the quiz, its hash is checked against the database. If the hash exists, the question is discarded, and a new one is generated.
- **Alternatives Considered**:
    - Storing all questions in a flat file: Less efficient for searching as the number of questions grows.
    - In-memory set: Does not provide persistence between application runs.

## 2. AI Model for Question Generation

- **Decision**: Use the `Gemini 1.5 Pro` model via the `google-generativeai` Python library.
- **Rationale**: The task requires understanding potentially long and complex documents and generating nuanced questions. Gemini 1.5 Pro offers a large context window and strong reasoning and instruction-following capabilities, making it well-suited for this purpose.
- **Alternatives Considered**:
    - Other models (e.g., GPT-4, Claude 3): Gemini 1.5 Pro provides a competitive balance of performance, cost, and feature set (like a large context window) for this specific use case.

## 3. PDF Text Extraction Library

- **Decision**: Use the `pdfplumber` Python library.
- **Rationale**: Constitution V mandates the removal of duplicate content like headers and footers. `pdfplumber` excels at extracting not just text but also its layout and positional data. This metadata can be used to heuristically identify and filter out content appearing in the same position on multiple pages.
- **Alternatives Considered**:
    - `PyPDF2`: A solid library for basic text extraction but provides less layout information, making header/footer removal more difficult.
    - `Tika`: Powerful but requires a Java dependency, adding complexity to the setup.

## 4. Handling of Edge Cases from Spec

- **Decision 1 (Invalid File Type)**: The application will check file extensions before processing. Files that are not `.pdf` or `.txt` will be ignored. A warning message will be logged for the user, indicating which files were skipped.
- **Decision 2 (Invalid User Input)**: The Command-Line Interface (CLI) will be built using Python's `argparse` library. The arguments for `--difficulty` and `--question-mix` will be configured with the `choices` parameter. This ensures that the CLI automatically validates user input and provides an immediate, helpful error message if an invalid option is provided, fulfilling the "fail-fast" principle.
