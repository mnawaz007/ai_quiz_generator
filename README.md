# AI Quiz Generator

This is a Command-Line Interface (CLI) tool designed to generate quizzes from PDF and TXT files using the Gemini 1.5 Pro AI model. It supports various question types, difficulty levels, and ensures question uniqueness across multiple runs.

## Features

- **Content Extraction**: Extracts text from PDF and TXT files.
- **Text Cleaning**: Removes common headers, footers, and duplicate sentences from extracted text.
- **AI-Powered Question Generation**: Leverages Gemini 1.5 Pro to create Multiple Choice (MCQ) and True/False questions.
- **Question Uniqueness**: Utilizes a local SQLite database to prevent repetitive questions across quizzes.
- **Customizable Quizzes**: Generate quizzes with a specified number of questions, difficulty level (easy, medium, hard), and question mix (MCQ, True/False, or mixed).
- **Answer Key Generation**: Automatically inserts an answer key after every 25 questions.
- **Topic Detection**: Simple rule-based topic identification from content.

## Installation

### Prerequisites

- Python 3.11 or higher
- An API key for the Gemini API. You can obtain one from the [Google AI Studio](https://aistudio.google.com/). Store this key in an environment variable named `GEMINI_API_KEY`.

### Steps

1. **Clone the repository:**

   ```bash
   git clone https://github.com/mnawaz007/ai_quiz_gen.git
   cd ai_quiz_gen
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the `ai-quiz-gen` command from the `src/ai_quiz_gen` directory, providing the necessary arguments.

### Command Signature

```bash
python src/ai_quiz_gen/main.py --files <file1.pdf> [<file2.txt>...] --num-questions <count> --difficulty <level> --type <mix>
```

### Arguments

- `--files`: (Required) One or more paths to the PDF or TXT documents for source material.
- `--num-questions`: (Required) Total number of questions to generate.
- `--difficulty`: (Required) Difficulty level: `easy`, `medium`, or `hard`.
- `--type`: (Required) Question mix: `mcq` (only multiple-choice), `tf` (only True/False), or `mix` (both).

### Examples

1. **Generate 10 easy multiple-choice questions from `chapter1.pdf`:**

   ```bash
   python src/ai_quiz_gen/main.py --files chapter1.pdf --num-questions 10 --difficulty easy --type mcq
   ```

2. **Generate 30 mixed-type hard questions from multiple documents:**

   ```bash
   python src/ai_quiz_gen/main.py --files essay.txt research.pdf --num-questions 30 --difficulty hard --type mix
   ```

### Output Example

The quiz will be printed to the console in plain text:

```text
1. What is the primary function of the mitochondria?
A. Protein synthesis
B. Energy production
C. Waste removal
D. Cellular transport

2. The Earth is the third planet from the sun.
True / False

...

--- Answer Key ---
1. B
2. True
...
```

## Development

### Testing

Tests can be run using `pytest`:

```bash
pytest
```

*(Note: Test files are not yet implemented.)*

## Contributing

[Instructions for contributing...]

## License

[License Information...]
