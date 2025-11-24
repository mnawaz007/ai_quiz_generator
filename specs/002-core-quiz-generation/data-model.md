# Data Models for AI Quiz Generator

This document defines the primary data structures used in the Core Quiz Generation feature.

## 1. SourceDocument

Represents the content provided by the user.

- **`file_path`**: `string` - The absolute path to the original uploaded file.
- **`raw_text`**: `string` - The complete, unprocessed text extracted from the file.
- **`cleaned_text`**: `string` - The processed text after removing headers, footers, and duplicate sentences. This is the content used for quiz generation.
- **`detected_topics`**: `list[string]` - A list of topics automatically identified from the content.

## 2. Question

Represents a single question in a quiz.

- **`question_text`**: `string` - The full text of the question.
- **`question_type`**: `enum('mcq', 'true_false')` - The type of the question.
- **`difficulty`**: `enum('easy', 'medium', 'hard')` - The difficulty level.
- **`options`**: `list[string]` - A list of 4 possible answers for MCQs. Empty for True/False questions.
- **`correct_answer`**: `string` - The text of the correct answer. For MCQs, this must match one of the `options`. For True/False, this is either "True" or "False".

## 3. Quiz

Represents the final collection of questions to be delivered to the user.

- **`questions`**: `list[Question]` - An ordered list of `Question` objects.
- **`answer_keys`**: `dict[int, list[string]]` - A mapping of where answer keys should be inserted. For example, `{25: ["1. A", "2. C", ...]}`.

## 4. GeneratedQuestionHash

A record used to ensure question uniqueness across multiple runs. This will be the model for the SQLite table.

- **`question_hash`**: `string` (Primary Key) - A SHA-256 hash of the `question_text`.
- **`created_at`**: `datetime` - A timestamp indicating when the question was first generated.
