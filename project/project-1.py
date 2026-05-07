import random
questions = {
    "What is the keyword to define a funtion in python?": "def",
    "which data type is used to store true or false values?": "boolean",
    "what is the correct file extension for python files?": ".py",
    "which symol is used to comment in python": "#",
    "what funtion is used to get input from the user?": "input",
    "how do you start a for loop in python?": "for",
    "what is the output of 2 ** 3 in python?": "8",
    "what keyword is used to import a module in python?": "import",
    "what does the len() funtion return?":"length",
    "what is the result of 10 // 3in python": "3"
}
def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0
    
    selected_question = random.sample(questions_list,total_questions)
    for idx, question in enumerate(selected_question):
        print(f"{idx + 1}.{question}")
        user_answer = input("your answer: ").lower().strip()
        correct_answer = questions[question]
        
        if user_answer == correct_answer.lower():
            print("correct!\n")
            score += 1
        else:
            print(f"wrong. the corrct answer is: {correct_answer}.\n")
            
    print(f"game over! your final score is: {score}/{total_questions}")
        
python_trivia_game()
