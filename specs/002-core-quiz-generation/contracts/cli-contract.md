# CLI Contract: `ai-quiz-gen`

This document defines the command-line interface for the AI Quiz Generator.

## Command Signature

```bash
ai-quiz-gen --files <file1.pdf> [<file2.txt>...] --num-questions <count> --difficulty <level> --type <mix>
```

## Arguments

### `--files`

- **Type**: `list[string]`
- **Required**: Yes
- **Description**: One or more file paths to the PDF or TXT documents to be used as source material.

### `--num-questions`

- **Type**: `int`
- **Required**: Yes
- **Description**: The total number of questions to generate for the quiz.

### `--difficulty`

- **Type**: `string`
- **Required**: Yes
- **Choices**: `easy`, `medium`, `hard`
- **Description**: The desired difficulty level for the questions.

### `--type`

- **Type**: `string`
- **Required**: Yes
- **Choices**: `mcq`, `tf`, `mix`
- **Description**: The desired mix of questions. `mcq` for only Multiple Choice, `tf` for only True/False, and `mix` for a combination of both.

## Example Usage

```bash
# Generate 20 easy multiple-choice questions from a single PDF
ai-quiz-gen --files chapter1.pdf --num-questions 20 --difficulty easy --type mcq

# Generate 50 hard questions (mixed types) from multiple files
ai-quiz-gen --files doc1.txt doc2.pdf --num-questions 50 --difficulty hard --type mix
```
