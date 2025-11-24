import os
import google.generativeai as genai
from typing import List, Dict, Optional
from .models import Question, SourceDocument
import re
import sys
import hashlib
from .database import create_db_and_tables, SessionLocal, add_question_hash, hash_exists

class QuizGenerator:
    def __init__(self, api_key: Optional[str] = None):
        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError(
                    "GEMINI_API_KEY not found. Please set the environment variable "
                    "or pass it directly to the QuizGenerator constructor."
                )
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-pro-latest')
        create_db_and_tables() 

    def generate_questions(self, 
                           content: str, 
                           num_questions: int, 
                           difficulty: str, 
                           question_type_mix: str,
                           existing_question_hashes: List[str] = None) -> List[Question]:
        """
        Generates quiz questions using the Gemini API based on the provided content and parameters.
        Checks and stores question hashes for uniqueness.
        """
        if existing_question_hashes is None:
            existing_question_hashes = []

        prompt = self._construct_prompt(content, num_questions, difficulty, question_type_mix)
        
        try:
            response = self.model.generate_content(prompt)
            questions_raw_text = response.text
            
            parsed_questions = self._parse_gemini_response(questions_raw_text, difficulty, question_type_mix)
            
            final_questions: List[Question] = []
            db_session = SessionLocal()
            try:
                for q in parsed_questions:
                    question_hash = hashlib.sha256(q.question_text.encode('utf-8')).hexdigest()
                    if not hash_exists(db_session, question_hash):
                        final_questions.append(q)
                        add_question_hash(db_session, question_hash)
            finally:
                db_session.close()

            # Handle insufficient content: Constitution VIII
            if len(final_questions) < num_questions:
                print(f"Note: Only {len(final_questions)} questions could be generated "
                      f"from the provided content, instead of the requested {num_questions}. "
                      f"Content might be insufficient or questions were duplicates.", file=sys.stderr)

            return final_questions
        except Exception as e:
            print(f"Error generating content with Gemini API: {e}", file=sys.stderr)
            return []

    def _construct_prompt(self, 
                          content: str, 
                          num_questions: int, 
                          difficulty: str, 
                          question_type_mix: str) -> str:
        """Constructs the prompt string for the Gemini model."""
        
        type_description = ""
        if question_type_mix == 'mcq':
            type_description = "multiple-choice questions (MCQs) with 4 options (A, B, C, D) and only one correct answer."
        elif question_type_mix == 'tf':
            type_description = "True/False questions."
        elif question_type_mix == 'mix':
            type_description = "a mix of multiple-choice questions (MCQs) with 4 options (A, B, C, D) and True/False questions."

        mcq_format_rule = "For MCQs, use format: 'Question text\nA. Option A\nB. Option B\nC. Option C\nD. Option D\nCorrect Answer: [Letter]'"
        tf_format_rule = "For True/False questions, use format: 'Statement True / False\nCorrect Answer: [True/False]'"

        prompt = (
            f"Generate {num_questions} {difficulty} difficulty {type_description} "
            f"based on the following text:\n\n{content}\n\n"
            f"Each question should be unique and directly derive from the provided text. "
            f"Do NOT hallucinate content. The difficulty level should affect the depth of concepts and complexity of options.\n\n"
            f"{mcq_format_rule if 'mcq' in question_type_mix or question_type_mix == 'mix' else ''}\n"
            f"{tf_format_rule if 'tf' in question_type_mix or question_type_mix == 'mix' else ''}\n\n"
            f"Ensure distractors for MCQs are meaningful and relevant. "
            f"Provide only the questions and their correct answers. Do NOT include explanations. "
            f"Generate exactly {num_questions} questions if possible. If not enough content, generate fewer and state that."
        )
        return prompt

    def _parse_gemini_response(self, raw_text: str, difficulty: str, question_type_mix: str) -> List[Question]:
        """
        Parses the raw text response from the Gemini model into a list of Question objects.
        """
        questions: List[Question] = []
        
        question_blocks = re.split(r'\n(?=\d+\.\s)', raw_text.strip())
        if len(question_blocks) == 1 and not question_blocks[0].strip().startswith("1."):
            question_blocks = raw_text.strip().split("\n\n")

        for block in question_blocks:
            block = block.strip()
            if not block:
                continue

            question_text = ""
            options: List[str] = []
            correct_answer = ""
            q_type = ""

            mcq_match = re.match(r'^(.*?)\n\s*A\.\s*(.*?)\n\s*B\.\s*(.*?)\n\s*C\.\s*(.*?)\n\s*D\.\s*(.*?)\n\s*Correct Answer:\s*([A-D])', block, re.DOTALL)
            if mcq_match:
                question_text = mcq_match.group(1).strip()
                options = [mcq_match.group(2).strip(), mcq_match.group(3).strip(), mcq_match.group(4).strip(), mcq_match.group(5).strip()]
                correct_option_letter = mcq_match.group(6).strip()
                
                try:
                    correct_answer = options[ord(correct_option_letter.upper()) - ord('A')]
                except (IndexError, TypeError):
                    correct_answer = f"Option {correct_option_letter}" 
                q_type = "mcq"
            else:
                tf_match = re.match(r'^(.*?)\s*(True|False)\s*\n\s*Correct Answer:\s*(True|False)', block, re.DOTALL | re.IGNORECASE)
                if tf_match:
                    question_text = tf_match.group(1).strip()
                    correct_answer = tf_match.group(3).strip().capitalize()
                    q_type = "true_false"
                else:
                    general_match = re.match(r'^(.*?)\nCorrect Answer:\s*(.+)', block, re.DOTALL)
                    if general_match:
                        question_text = general_match.group(1).strip()
                        correct_answer = general_match.group(2).strip()
                        q_type = "unknown" 
                    else:
                        print(f"Warning: Could not parse question block: \n{block[:200]}...", file=sys.stderr)
                        continue

            if question_text and correct_answer and q_type != "unknown":
                try:
                    questions.append(Question(
                        question_text=question_text,
                        question_type=q_type,
                        difficulty=difficulty, 
                        options=options,
                        correct_answer=correct_answer
                    ))
                except Exception as e:
                    print(f"Error creating Question model for block: \n{block[:200]}...\nError: {e}", file=sys.stderr)
        return questions

    def _generate_answer_key(self, questions: List[Question]) -> List[str]:
        """Generates a list of strings representing the answer key."""
        answer_key_lines = ["--- Answer Key ---"]
        for i, q in enumerate(questions):
            prefix = ""
            if q.question_type == "mcq":
                try:
                    correct_letter = chr(ord('A') + q.options.index(q.correct_answer))
                    prefix = f"{i+1}. {correct_letter}"
                except ValueError:
                    prefix = f"{i+1}. (Error: Answer not found in options)"
            elif q.question_type == "true_false":
                prefix = f"{i+1}. {q.correct_answer}"
            else:
                prefix = f"{i+1}. {q.correct_answer}"

            answer_key_lines.append(prefix)
        return answer_key_lines

    def format_quiz_output(self, questions: List[Question]) -> str:
        """
        Formats the generated quiz questions and inserts answer keys every 25 questions.
        """
        output_lines: List[str] = []
        answer_key_questions: List[Question] = [] 

        for i, q in enumerate(questions):
            output_lines.append(f"{i+1}. {q.question_text}")
            if q.question_type == "mcq":
                for j, option in enumerate(q.options):
                    output_lines.append(f"{chr(ord('A') + j)}. {option}")
            output_lines.append("")
            
            answer_key_questions.append(q)

            if (i + 1) % 25 == 0 and (i + 1) < len(questions):
                output_lines.extend(self._generate_answer_key(answer_key_questions))
                output_lines.append("\n") 
                answer_key_questions = [] 
        
        if answer_key_questions:
            output_lines.extend(self._generate_answer_key(answer_key_questions))

        return "\n".join(output_lines)
