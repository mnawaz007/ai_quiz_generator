# Tasks: Core Quiz Generation

**Input**: Design documents from `/specs/002-core-quiz-generation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md

**Tests**: No explicit request for test generation in the feature specification, so test tasks are not included at this stage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project Python CLI application.

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Basic project structure and dependency setup.

- [X] T001 Create project directory structure: `src/ai_quiz_gen/`, `tests/`
- [X] T002 Initialize Python project (e.g., `venv`) and create `requirements.txt`
- [X] T003 Add core dependencies to `requirements.txt`: `google-generativeai`, `pdfplumber`, `argparse`, `sqlalchemy`, `pytest`
- [X] T004 Configure `pytest` for testing environment in `pyproject.toml` or `pytest.ini`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T005 [P] Create base models (`Question`, `Quiz`, `SourceDocument`, `GeneratedQuestionHash`) in `src/ai_quiz_gen/models.py`
- [X] T006 [P] Setup SQLite database for question uniqueness in `src/ai_quiz_gen/database.py`
- [X] T007 [P] Implement content extraction from PDF (`pdfplumber`) and TXT files in `src/ai_quiz_gen/content.py`
- [X] T008 [P] Implement text cleaning (header/footer removal, deduplication) in `src/ai_quiz_gen/content.py`
- [X] T009 [P] Implement CLI argument parsing (`argparse`) in `src/ai_quiz_gen/cli.py`
- [X] T010 Create main entry point `src/ai_quiz_gen/main.py` and initial setup for calling CLI.

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Generate Quiz from Text (Priority: P1) 🎯 MVP

**Goal**: Implement the core logic to generate a plain-text quiz with answer keys from provided content, based on user parameters.

**Independent Test**: The system can be given a single text file and a set of parameters (number of questions, difficulty, type) and produce a valid, plain-text quiz with an answer key.

### Implementation for User Story 1

- [X] T011 [US1] Implement core question generation logic using Gemini 1.5 Pro in `src/ai_quiz_gen/generator.py`
- [X] T012 [US1] Handle question types (MCQ, True/False) and difficulty levels in `src/ai_quiz_gen/generator.py`
- [X] T013 [US1] Implement answer key generation and insertion after every 25 questions in `src/ai_quiz_gen/generator.py`
- [X] T014 [US1] Integrate `generator.py` with `cli.py` and `content.py` for full quiz generation flow in `src/ai_quiz_gen/main.py`
- [X] T015 [US1] Implement final output formatting to plain text (including question numbering and answer key format) in `src/ai_quiz_gen/main.py`

**Checkpoint**: User Story 1 should be fully functional and testable independently.

---

## Phase 4: User Story 2 - Content Processing and Uniqueness (Priority: P2)

**Goal**: Enhance the system to ensure question uniqueness across quizzes and robust content processing, including handling insufficient content and identifying topics.

**Independent Test**: Uploading the same file twice for two separate quizzes results in two different sets of questions.

### Implementation for User Story 2

- [X] T016 [US2] Integrate `database.py` with `generator.py` to check and store question hashes for uniqueness in `src/ai_quiz_gen/generator.py`
- [X] T017 [US2] Implement logic to handle insufficient content (generate what's possible, notify user politely) in `src/ai_quiz_gen/generator.py` or `src/ai_quiz_gen/cli.py`
- [X] T018 [US2] Implement automatic topic detection within `src/ai_quiz_gen/content.py` (simple rule-based approach).

**Checkpoint**: User Story 1 AND 2 should now both work, with uniqueness and robust content handling.

---

## Final Phase: Polish & Cross-Cutting Concerns

**Purpose**: Address quality, usability, and cross-cutting concerns.

- [X] T019 Implement comprehensive error handling and logging throughout `src/ai_quiz_gen/`
- [X] T020 Update `README.md` with detailed installation, configuration, and usage instructions
- [X] T021 Run quickstart.md validation and end-to-end integration tests to ensure all success criteria are met. (Manual validation by user required)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3 & 4)**: All depend on Foundational phase completion.
  - User Story 1 (P1) can proceed after Foundational.
  - User Story 2 (P2) can proceed after Foundational, and can integrate with US1.
- **Polish (Final Phase)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories for core functionality.
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Integrates with US1 components (e.g., generator) but should be independently testable for its specific features (uniqueness, content handling).

### Within Each User Story

- Models before services.
- Services before generator/CLI integration.
- Core implementation before integration.

### Parallel Opportunities

- **Phase 1 (Setup)**: All tasks marked [P] can run in parallel.
- **Phase 2 (Foundational)**: Tasks T005, T006, T007, T008, T009 can largely be parallelized.
- **User Stories**: Once Foundational is complete, User Story 1 and User Story 2 can be developed somewhat in parallel, with careful integration. However, for a single developer, a sequential approach (P1 then P2) is recommended.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently.
5. Deploy/demo if ready.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready.
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!).
3. Add User Story 2 → Test independently → Deploy/Demo.

---

## Notes

- [P] tasks = different files, no dependencies.
- [Story] label maps task to specific user story for traceability.
- Each user story should be independently completable and testable.
- Commit after each task or logical group.
- Stop at any checkpoint to validate story independently.
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence.
