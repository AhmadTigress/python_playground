def parse_questions(file_path):
    # Open and read the file
    with open(file_path, 'r') as file:
        lines = file.readlines()  # Read all the lines from the file

    questions = []  # This list will hold all the questions and their options
    current_question = ""  # To store the current question being processed
    options = []  # To store the current options for the question

    for line in lines:
        line = line.strip()  # Remove extra spaces and newlines

        # Check if the line is a question (starts with a number)
        if line and line[0].isdigit():
            # If we already have a question, save the previous question and its options
            if current_question:
                questions.append([current_question, options])
                options = []  # Reset the options for the next question

            # Set the current line as the new question
            current_question = line

        # Check if the line is an option (starts with a letter and ')')
        elif line and line[0].isalpha() and line[1] == ')':
            options.append(line)  # Add the option to the current list of options

    # Add the last question and its options (after the loop ends)
    if current_question:
        questions.append([current_question, options])

    return questions

# Example usage
file_path = 'questions.txt'  # Your file path
questions_list = parse_questions(file_path)

# Display the result in a simple format
for question, options in questions_list:
    print(question)
    for option in options:
        print(option)
    print()  # Blank line between questions
