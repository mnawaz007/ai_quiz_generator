# Quickstart Guide: AI Quiz Generator CLI

This guide provides basic instructions for setting up and running the AI Quiz Generator.

## 1. Prerequisites

- Python 3.11 or higher
- An API key for the Gemini API, stored in an environment variable named `GEMINI_API_KEY`.

## 2. Installation

Clone the repository and install the required dependencies.

```bash
# Clone the repository
git clone https://github.com/mnawaz007/ai_quiz_gen.git
cd ai_quiz_gen

# Install dependencies
pip install -r requirements.txt
```

*(Note: `requirements.txt` will be created during the implementation phase.)*

## 3. Running the Generator

Execute the main script from the `src` directory, providing the necessary arguments.

### Basic Example

This command will generate a 15-question, medium-difficulty quiz of mixed question types from `my-document.pdf`.

```bash
python src/ai_quiz_gen/main.py \
  --files my-document.pdf \
  --num-questions 15 \
  --difficulty medium \
  --type mix
```

### Output

The output will be printed directly to the console in plain text format. If the number of questions exceeds 25, an answer key will be inserted after the 25th question.

```text
1. What is the primary function of the mitochondria?
(A) Protein synthesis
(B) Energy production
(C) Waste removal
(D) Cellular transport

2. The Earth is the third planet from the sun.
True / False

... 

--- Answer Key ---
1. B
2. True
...
```
