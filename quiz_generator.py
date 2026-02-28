import os
import json
import openai

# Ensure you set your OPENAI_API_KEY environment variable.
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# Function to generate quiz using OpenAI GPT-4o-mini API
def generate_quiz(notes, num_questions, difficulty, question_type):
    """
    Generates a quiz based on provided parameters using OpenAI GPT-4o-mini API.
    
    Args:
        notes (str): Notes or context for the quiz.
        num_questions (int): Number of questions to generate (1-20).
        difficulty (str): Difficulty level (Easy/Medium/Hard).
        question_type (str): Type of questions (multiple_choice, true_false, short_answer, fill_blank).
    
    Returns:
        dict: Generated quiz questions and answers.
    """
    openai.api_key = OPENAI_API_KEY
    try:
        response = openai.ChatCompletion.create(
            model='gpt-4o-mini',
            messages=[{'role': 'user', 'content': f'Generate a {difficulty} {num_questions} {question_type} quiz based on: {notes}'}],
            temperature=0.7
        )
        return response['choices'][0]['message']['content']
    except openai.error.OpenAIError as e:
        print(f'Error generating quiz: {e}')
        return None

# Function to format the quiz for console display
def format_quiz(quiz):
    """
    Formats the generated quiz for console display.
    
    Args:
        quiz (dict): Quiz data.
    
    Returns:
        str: Formatted quiz string.
    """
    formatted = ''
    for idx, question in enumerate(quiz, 1):
        formatted += f'Q{idx}: {question}\n'
    return formatted

# Function to save quiz to a JSON file
def save_quiz_json(quiz, filename='quiz.json'):
    """
    Saves the generated quiz to a JSON file.
    
    Args:
        quiz (dict): Quiz data to save.
        filename (str): The name of the JSON file.
    """
    try:
        with open(filename, 'w') as json_file:
            json.dump(quiz, json_file, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f'Error saving quiz to JSON: {e}')

# Main entry point for the application
if __name__ == '__main__':
    try:
        notes = input('Enter your notes: ')
        num_questions = int(input('Enter number of questions (1-20): '))
        if num_questions < 1 or num_questions > 20:
            print('Number of questions must be between 1 and 20.')
            exit(1)
        difficulty = input('Enter difficulty level (Easy/Medium/Hard): ').capitalize()
        if difficulty not in ['Easy', 'Medium', 'Hard']:
            print('Invalid difficulty level.')
            exit(1)
        question_type = input('Enter question type (multiple_choice, true_false, short_answer, fill_blank): ')
        quiz = generate_quiz(notes, num_questions, difficulty, question_type)
        if quiz:
            print(format_quiz(quiz))
            save_quiz_json(quiz)
    except Exception as e:
        print(f'An error occurred: {e}')