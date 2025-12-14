with open('./Input/Names/invited_names.txt', 'r') as names_file:
    names = names_file.readlines()

with open('./Input/Letters/starting_letter.txt') as letter:
    letter_content = letter.read()

    for name in names:
        name = name.strip()
        with open(f'./Output/ReadyToSend/letter_for_{name}.txt', 'w') as personal_letter:
            personal_letter.write(letter_content.replace('[name]', name))
