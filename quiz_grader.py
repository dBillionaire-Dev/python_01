#!/usr/bin/env python3
"""
Student Quiz Grader
Grade student quiz answers against an answer key.
"""


def grade_quiz(student_answers, answer_key, points_per_question=20):
    """
    Grade a student's quiz answers against the answer key.
    
    Args:
        student_answers: List of student's answers
        answer_key: List of correct answers
        points_per_question: Points awarded for each correct answer
        
    Returns:
        Tuple of (total_score, correct_count, attempted_count, details)
    """
    total_score = 0
    correct_count = 0
    details = []
    
    # Determine how many questions to grade (handle case where lists have different lengths)
    num_questions = len(answer_key)
    num_attempted = len(student_answers)
    
    print("\n" + "=" * 70)
    print("          QUIZ GRADING REPORT")
    print("=" * 70)
    print(f"{'Question':<12} {'Correct Answer':<18} {'Student Answer':<18} {'Result':<15}")
    print("-" * 70)
    
    # Loop through each question in the answer key
    for i in range(num_questions):
        question_num = i + 1
        correct_answer = answer_key[i]
        
        try:
            # Try to get the student's answer
            student_answer = student_answers[i]
            
            # Compare answers
            if student_answer.upper() == correct_answer.upper():
                total_score += points_per_question
                correct_count += 1
                result = "✓ Correct"
                details.append({
                    'question': question_num,
                    'correct': True,
                    'points': points_per_question
                })
                print(f"Q{question_num:<11} {correct_answer:<18} {student_answer:<18} {result:<15} (+{points_per_question})")
            else:
                result = "✗ Incorrect"
                details.append({
                    'question': question_num,
                    'correct': False,
                    'points': 0
                })
                print(f"Q{question_num:<11} {correct_answer:<18} {student_answer:<18} {result:<15} (0)")
                
        except IndexError:
            # Student didn't answer this question
            result = "⊘ Skipped"
            details.append({
                'question': question_num,
                'correct': False,
                'points': 0,
                'skipped': True
            })
            print(f"Q{question_num:<11} {correct_answer:<18} {'(not answered)':<18} {result:<15} (0)")
    
    print("=" * 70)
    
    return total_score, correct_count, num_attempted, details


def display_summary(total_score, correct_count, attempted_count, total_questions):
    """
    Display a summary of the quiz results.
    
    Args:
        total_score: Total points earned
        correct_count: Number of correct answers
        attempted_count: Number of questions attempted
        total_questions: Total number of questions in the quiz
    """
    max_score = total_questions * 20
    percentage = (total_score / max_score) * 100 if max_score > 0 else 0
    
    print("\n" + "=" * 70)
    print("          QUIZ SUMMARY")
    print("=" * 70)
    print(f"Total Questions:      {total_questions}")
    print(f"Questions Attempted:  {attempted_count}")
    print(f"Questions Skipped:    {total_questions - attempted_count}")
    print(f"Correct Answers:      {correct_count}")
    print(f"Incorrect Answers:    {attempted_count - correct_count}")
    print("-" * 70)
    print(f"Total Score:          {total_score}/{max_score} points")
    print(f"Percentage:           {percentage:.1f}%")
    print("-" * 70)
    
    # Grade letter
    if percentage >= 90:
        grade = "A"
        emoji = "🌟"
    elif percentage >= 80:
        grade = "B"
        emoji = "👍"
    elif percentage >= 70:
        grade = "C"
        emoji = "👌"
    elif percentage >= 60:
        grade = "D"
        emoji = "📚"
    else:
        grade = "F"
        emoji = "📖"
    
    print(f"Letter Grade:         {grade} {emoji}")
    print("=" * 70)


def get_student_answers():
    """
    Get student answers from user input.
    
    Returns:
        List of student answers
    """
    print("\nEnter the student's answers (A, B, C, D, or E)")
    print("Press Enter without typing to skip a question")
    print("Type 'done' when finished entering answers")
    print("-" * 70)
    
    answers = []
    question_num = 1
    
    while True:
        try:
            answer = input(f"Question {question_num} answer: ").strip().upper()
            
            if answer.lower() == 'done':
                break
            
            if answer == '':
                # Skip this question - don't add to list
                print("  → Question skipped")
                question_num += 1
                continue
            
            if answer in ['A', 'B', 'C', 'D', 'E']:
                answers.append(answer)
                question_num += 1
            else:
                print("  ❌ Invalid answer! Please enter A, B, C, D, or E")
                
        except KeyboardInterrupt:
            print("\n\nInput cancelled.")
            break
    
    return answers


def main():
    """Main quiz grading program"""
    print("📝 Welcome to the Student Quiz Grader!")
    
    # Define the answer key
    answer_key = ['A', 'B', 'C', 'A', 'D']
    
    print(f"\nThis quiz has {len(answer_key)} questions.")
    print("Each correct answer is worth 20 points.")
    print(f"Maximum possible score: {len(answer_key) * 20} points")
    
    while True:
        print("\n" + "=" * 70)
        print("Options:")
        print("1. Grade a new quiz")
        print("2. Use sample student answers")
        print("3. View answer key")
        print("4. Exit")
        print("=" * 70)
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                # Get student answers from user
                student_answers = get_student_answers()
                
                if not student_answers:
                    print("\n❌ No answers entered. Returning to menu.")
                    continue
                
                # Grade the quiz
                score, correct, attempted, details = grade_quiz(student_answers, answer_key)
                display_summary(score, correct, attempted, len(answer_key))
                
            elif choice == '2':
                # Use sample data
                print("\nChoose a sample:")
                print("1. Perfect score (all correct)")
                print("2. Good score (4 correct, 1 wrong)")
                print("3. Skipped last question (4 attempted)")
                print("4. Only answered first 3 questions")
                
                sample_choice = input("Enter sample number (1-4): ").strip()
                
                samples = {
                    '1': ['A', 'B', 'C', 'A', 'D'],      # Perfect
                    '2': ['A', 'B', 'C', 'A', 'C'],      # 4 correct
                    '3': ['A', 'B', 'C', 'A'],           # Skipped last
                    '4': ['A', 'C', 'C']                 # Only 3 answers
                }
                
                if sample_choice in samples:
                    student_answers = samples[sample_choice]
                    print(f"\nUsing sample answers: {student_answers}")
                    score, correct, attempted, details = grade_quiz(student_answers, answer_key)
                    display_summary(score, correct, attempted, len(answer_key))
                else:
                    print("❌ Invalid sample choice!")
                    
            elif choice == '3':
                # Display answer key
                print("\n" + "=" * 70)
                print("          ANSWER KEY")
                print("=" * 70)
                for i, answer in enumerate(answer_key, 1):
                    print(f"Question {i}: {answer}")
                print("=" * 70)
                
            elif choice == '4':
                print("\nThank you for using the Student Quiz Grader!")
                break
                
            else:
                print("❌ Invalid choice! Please enter 1, 2, 3, or 4.")
                
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
            
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
