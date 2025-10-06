#!/usr/bin/env python3
import rospy
import random

def generate_question():
    operations = ['+', '-', '*', '/']
    op = random.choice(operations)

    if op == '+':
        a, b = random.randint(1, 10), random.randint(1, 10)
        answer = a + b
    elif op == '-':
        a, b = random.randint(1, 10), random.randint(1, 10)
        a, b = max(a, b), min(a, b)  # ensure non-negative result
        answer = a - b
    elif op == '*':
        a, b = random.randint(1, 10), random.randint(1, 10)
        answer = a * b
    elif op == '/':
        b = random.randint(1, 10)
        answer = random.randint(1, 10)
        a = answer * b  # ensures clean division
    return f"{a} {op} {b} = ?", answer

def run_quiz():
    rospy.init_node('math_quiz_node', anonymous=True)
    score = 0
    total_questions = 5

    print("\n=== ROS Math Quiz ===")
    print(f"Answer {total_questions} questions:\n")

    for i in range(1, total_questions + 1):
        question, correct = generate_question()
        try:
            user_input = input(f"Q{i}: {question} ")
            user_answer = float(user_input)
            if abs(user_answer - correct) < 0.01:
                print(" Correct!\n")
                score += 1
            else:
                print(f" Wrong! Correct answer: {correct}\n")
        except ValueError:
            print(f" Invalid input. Correct answer was: {correct}\n")

    print(f" Finished! Your score: {score}/{total_questions}")

if __name__ == "__main__":
    try:
        run_quiz()
    except rospy.ROSInterruptException:
        pass
