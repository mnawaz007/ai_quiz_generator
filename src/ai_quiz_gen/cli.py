import argparse
from typing import List

def parse_args(args: List[str] = None) -> argparse.Namespace:
    """
    Parses command-line arguments for the AI Quiz Generator.
    """
    parser = argparse.ArgumentParser(
        description="Generate quizzes from PDF/TXT files using AI."
    )

    parser.add_argument(
        '--files',
        metavar='FILE',
        type=str,
        nargs='+',
        required=True,
        help='One or more file paths to the PDF or TXT documents.'
    )

    parser.add_argument(
        '--num-questions',
        type=int,
        required=True,
        help='The total number of questions to generate for the quiz.'
    )

    parser.add_argument(
        '--difficulty',
        type=str,
        choices=['easy', 'medium', 'hard'],
        required=True,
        help='The desired difficulty level for the questions (easy, medium, hard).'
    )

    parser.add_argument(
        '--type',
        type=str,
        choices=['mcq', 'tf', 'mix'],
        required=True,
        help='The desired mix of questions (mcq, tf, mix).'
    )

    if args is not None:
        return parser.parse_args(args)
    else:
        return parser.parse_args()

if __name__ == '__main__':
    # Example usage for testing purposes
    test_args = ['--files', 'doc1.pdf', 'doc2.txt', '--num-questions', '10', '--difficulty', 'easy', '--type', 'mcq']
    parsed_args = parse_args(test_args)
    print("Parsed Arguments:")
    print(f"  Files: {parsed_args.files}")
    print(f"  Number of Questions: {parsed_args.num_questions}")
    print(f"  Difficulty: {parsed_args.difficulty}")
    print(f"  Type: {parsed_args.type}")

    # Test with invalid choices
    try:
        parse_args(['--files', 'doc.pdf', '--num-questions', '5', '--difficulty', 'invalid', '--type', 'mix'])
    except SystemExit:
        print("\nSuccessfully caught invalid difficulty argument.")

    try:
        parse_args(['--files', 'doc.pdf', '--num-questions', '5', '--difficulty', 'easy', '--type', 'invalid'])
    except SystemExit:
        print("Successfully caught invalid type argument.")
