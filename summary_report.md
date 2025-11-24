To deploy your AI Quiz Generator, you have several common options for Python CLI applications. Below, I'll detail the process for packaging it as a Python package for distribution via PyPI, as it's a standard and robust method. I'll also briefly mention simpler alternatives like script distribution and containerization.

## Option 1: Distribute as a Python Package (Recommended for broader use)

This method allows users to install your tool using `pip`.

### Steps:

1.  **Create `pyproject.toml` or `setup.py`**:
    Modern Python packaging uses `pyproject.toml`. You'll need to define your project metadata, dependencies, and entry points.

    Here's an example `pyproject.toml` to place in your project root:

    ```toml
    [build-system]
    requires = ["setuptools>=61.0"]
    build-backend = "setuptools.build_meta"

    [project]
    name = "ai-quiz-gen"
    version = "0.1.0"
    authors = [
      { name="Your Name", email="your.email@example.com" },
    ]
    description = "A CLI tool to generate quizzes from PDF/TXT using Gemini AI."
    readme = "README.md"
    requires-python = ">=3.11"
    classifiers = [
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ]
    dependencies = [
        "google-generativeai",
        "pdfplumber",
        "argparse", # argparse is usually built-in, but listing for clarity
        "sqlalchemy",
        # pytest is a dev dependency, not for runtime, so keep it out of here
    ]

    [project.scripts]
    ai-quiz-gen = "ai_quiz_gen.main:main"

    [project.urls]
    "Homepage" = "https://github.com/mnawaz007/ai_quiz_gen"
    "Bug Tracker" = "https://github.com/mnawaz007/ai_quiz_gen/issues"
    ```

    *   **Note**: Replace `"Your Name"` and `"your.email@example.com"` with your actual details.
    *   The `[project.scripts]` section is crucial; it defines the command `ai-quiz-gen` that will execute `ai_quiz_gen.main:main` when installed.

2.  **Install build tools**:
    You'll need `build` and `twine`.

    ```bash
    pip install --upgrade build twine
    ```

3.  **Build your distribution packages**:
    Navigate to your project root (where `pyproject.toml` is) and run:

    ```bash
    python -m build
    ```
    This will create a `dist/` directory containing `.whl` (wheel) and `.tar.gz` (source archive) files.

4.  **Upload to TestPyPI (Highly Recommended for testing)**:
    Before uploading to the official PyPI, test your package on TestPyPI.

    ```bash
    twine upload --repository testpypi dist/*
    ```
    You will be prompted for your TestPyPI username and password (you'll need to register on [test.pypi.org](https://test.pypi.org/account/register/)).

5.  **Install and Test from TestPyPI**:
    Once uploaded, you can install your package from TestPyPI:

    ```bash
    pip install --index-url https://test.pypi.org/simple/ --no-deps ai-quiz-gen
    ```
    Then, try running your command: `ai-quiz-gen --help`

6.  **Upload to PyPI (Official)**:
    If testing on TestPyPI is successful, you can upload to the official PyPI:

    ```bash
    twine upload dist/*
    ```
    You'll need a PyPI account ([pypi.org/account/register/](https://pypi.org/account/register/)).

## Option 2: Simple Script Distribution

This is the simplest method, essentially what your `README.md` already outlines. Users clone the repo, install `requirements.txt`, and run the script directly.

### Steps:

1.  Ensure `README.md` is up-to-date with installation and usage instructions.
2.  Users will:
    ```bash
    git clone https://github.com/mnawaz007/ai_quiz_gen.git
    cd ai_quiz_gen
    python -m venv venv
    .\venv\Scripts\activate # or source venv/bin/activate
    pip install -r requirements.txt
    python src/ai_quiz_gen/main.py --files ...
    ```

## Option 3: Containerization (e.g., Docker)

For more isolated and reproducible environments, you can containerize your application.

### Steps:

1.  **Create a `Dockerfile`**:
    Example `Dockerfile` to place in your project root:

    ```dockerfile
    # Use an official Python runtime as a parent image
    FROM python:3.11-slim-buster

    # Set the working directory in the container
    WORKDIR /app

    # Copy the current directory contents into the container at /app
    COPY . /app

    # Install any needed packages specified in requirements.txt
    RUN pip install --no-cache-dir -r requirements.txt

    # Make port 80 available to the world outside this container (if it were a web app)
    # EXPOSE 80

    # Define environment variable for Gemini API Key
    ENV GEMINI_API_KEY=your_gemini_api_key_here # Or, pass during runtime with -e

    # Run main.py when the container launches
    ENTRYPOINT ["python", "src/ai_quiz_gen/main.py"]
    ```

2.  **Build the Docker image**:

    ```bash
    docker build -t ai-quiz-gen-app .
    ```

3.  **Run the Docker container**:

    ```bash
    docker run -e GEMINI_API_KEY="YOUR_ACTUAL_GEMINI_API_KEY" ai-quiz-gen-app --files /app/your_doc.pdf --num-questions 10 --difficulty easy --type mcq
    ```
    *   **Note**: You'll need to mount volumes for input files if they are not part of the image, or copy them into the container during the build.
    *   Replace `YOUR_ACTUAL_GEMINI_API_KEY` with your key.

---

I recommend starting with **Option 1 (Python Package)** if you intend for broader distribution, as it provides a professional installation experience. I can assist you further with setting up `pyproject.toml` or any other deployment method.