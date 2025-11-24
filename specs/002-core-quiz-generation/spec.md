# Feature Specification: Core Quiz Generation

**Feature Branch**: `002-core-quiz-generation`  
**Created**: 2025-11-25  
**Status**: Draft  
**Input**: AI Quiz Generator Constitution (`.specify/memory/constitution.md`)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Generate Quiz from Text (Priority: P1)

As a teacher, I want to upload a PDF or TXT file, specify the number of questions, difficulty, and question types, so that the system generates a quiz based on the file's content.

**Why this priority**: This is the core functionality that provides the primary value of the system.

**Independent Test**: The system can be given a single text file and a set of parameters and produce a valid, plain-text quiz with an answer key.

**Acceptance Scenarios**:

1. **Given** a user uploads `chapter1.txt`, **When** they request 10 `easy` `MCQ` questions, **Then** a plain text quiz with 10 MCQs and no answer key is generated.
2. **Given** a user uploads `long_document.pdf`, **When** they request 30 `medium` `Mix of both` questions, **Then** a plain text quiz with 30 mixed questions and one answer key after question 25 is generated.

---

### User Story 2 - Content Processing and Uniqueness (Priority: P2)

As a user, I want the system to automatically process the content from my uploaded files by removing duplicates and identifying topics, and ensure that I never see the same question twice, even if I re-upload the same content.

**Why this priority**: This ensures a high-quality, non-repetitive experience for the user.

**Independent Test**: Uploading the same file twice for two separate quizzes results in two different sets of questions.

**Acceptance Scenarios**:

1. **Given** a PDF with headers and footers on every page, **When** a quiz is generated, **Then** the content from headers and footers is not included in the quiz questions or answers.
2. **Given** the user generates a quiz, and then starts a new session with the same file, **When** they generate a second quiz, **Then** none of the questions from the first quiz appear in the second.

---

### Edge Cases

- What happens when the content is insufficient to generate the requested number of questions? (Constitution VIII: notify the user politely).
- What happens if the user uploads a file that is not a PDF or TXT?
- What happens if the user provides an invalid difficulty level or question mix?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST allow users to upload one or more PDF and TXT files.
- **FR-002**: The system MUST accept user input for:
    - Number of questions.
    - Difficulty level (`easy`, `medium`, `hard`).
    - Question mix (`Only MCQs`, `Only True/False`, `Mix of both`).
- **FR-003**: The system MUST extract all text from the uploaded files, combining them into a single content pool (Constitution V).
- **FR-004**: The system MUST remove duplicate sentences, headers, footers, and watermarks from the extracted text (Constitution V).
- **FR-005**: The system MUST generate a mix of Multiple Choice (MCQ) and True/False questions based on the user's preference (Constitution III).
- **FR-006**: The system MUST ensure questions are not repeated within a quiz or across subsequent quizzes from the same content (Constitution VI).
- **FR-007**: The system MUST output the quiz in a plain text format only (Constitution VII).
- **FR-008**: The system MUST insert an answer key after every 25 questions (Constitution IV).
- **FR-009**: If content is insufficient, the system MUST generate as many questions as possible and notify the user (Constitution VIII).

### Key Entities *(include if feature involves data)*

- **Quiz**: Represents the generated quiz. Attributes: List of Questions, Answer Keys.
- **Question**: A single quiz item. Attributes: Text, Type (MCQ/True/False), Difficulty, Correct Answer, Distractors.
- **SourceDocument**: The user-uploaded file. Attributes: Raw Content, Cleaned Content, Topics.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 95% of generated questions are grammatically correct and relevant to the source content.
- **SC-002**: Quiz generation for a 50-page PDF with a request for 50 questions completes in under 90 seconds.
- **SC-003**: Question uniqueness is maintained across 10 consecutive runs with the same source document.
