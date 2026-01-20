def extract_questions(file_path):
    # Open the file and read all lines
    with open(file_path, 'r') as file:
        lines = file.readlines()  # Read all lines into a list

    questions = []  # This will store all questions and their options
    question = ""  # To store the current question
    options = []  # To store the current options for the question

    for line in lines:
        line = line.strip()  # Remove any leading/trailing spaces and newlines

        # Check if the line is a question (starts with a number)
        if line and line[0].isdigit():
            if question:
                # If there's already a question, store the previous one with its options
                questions.append((question, options))
            # Update the current question and reset the options list
            question = line
            options = []  # Reset options for the new question

        # Check if the line is an option (starts with a letter followed by a ')')
        elif line and line[0].isalpha() and line[1] == ')':
            options.append(line)  # Add the option to the list of options

    # Add the last question and its options to the list
    if question:
        questions.append((question, options))

    return questions

# Example usage
file_path = 'questions.txt'  # Path to your text file
questions_list = extract_questions(file_path)

# Displaying the extracted questions and options
for question, options in questions_list:
    print(f"Question: {question}")
    for option in options:
        print(f"  {option}")
    print()  # Blank line between questions
