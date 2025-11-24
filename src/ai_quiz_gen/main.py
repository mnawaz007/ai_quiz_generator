import sys
import logging
from .cli import parse_args
from .content import extract_text_from_file, remove_common_headers_footers, remove_duplicate_sentences, identify_topics
from .generator import QuizGenerator
from .models import SourceDocument, Question 

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    args = parse_args()

    try:
        quiz_generator = QuizGenerator()
    except ValueError as e:
        logger.error(f"Initialization error: {e}")
        sys.exit(1)

    logger.info(f"Starting quiz generation with parameters:")
    logger.info(f"  Files: {args.files}")
    logger.info(f"  Number of Questions: {args.num_questions}")
    logger.info(f"  Difficulty: {args.difficulty}")
    logger.info(f"  Type: {args.type}")

    all_cleaned_text = ""
    source_documents = [] 

    for file_path in args.files:
        try:
            raw_text = extract_text_from_file(file_path)
            temp_cleaned_text = remove_common_headers_footers(raw_text)
            temp_cleaned_text = remove_duplicate_sentences(temp_cleaned_text)
            detected_topics = identify_topics(temp_cleaned_text) # Use the new topic detection
            
            source_doc = SourceDocument(
                file_path=file_path,
                raw_text=raw_text,
                cleaned_text=temp_cleaned_text,
                detected_topics=detected_topics
            )
            source_documents.append(source_doc)
            all_cleaned_text += temp_cleaned_text + "\n" 
            
        except ValueError as e:
            logger.warning(f"Skipping file {file_path}: {e}")
            continue
        except FileNotFoundError:
            logger.error(f"Error: File not found at {file_path}")
            sys.exit(1)

    if not all_cleaned_text.strip():
        logger.error("Error: No valid content extracted from provided files to generate a quiz.")
        sys.exit(1)
    
    # Generate questions
    generated_questions: List[Question] = quiz_generator.generate_questions(
        content=all_cleaned_text,
        num_questions=args.num_questions,
        difficulty=args.difficulty,
        question_type_mix=args.type
    )

    if not generated_questions:
        logger.warning("No questions were generated. Please check your input and content.")
        sys.exit(0) # Exit with 0 if no questions, but not necessarily an error condition

    # Format and print the quiz
    formatted_quiz_output = quiz_generator.format_quiz_output(generated_questions)
    print("\n--- Generated Quiz ---")
    print(formatted_quiz_output)
    logger.info("Quiz generation completed successfully.")

if __name__ == "__main__":
    main()
