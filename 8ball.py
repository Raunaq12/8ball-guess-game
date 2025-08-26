import random

messages = ['It is certain',
    'It is decidedly so',
    'Yes definitely',
    'Reply hazy try again',
    'Ask again later',
    'Concentrate and ask again',
    'My reply is no',
    'Outlook not so good',
    'Very doubtful']

while True:
    print('Write your question for the 8ball program or type q to quit the program')
    question = input('>')
    if question == 'q':
        print('8ball game exited!')
        break
    answer = messages[random.randint(0, len(messages)-1)]
    print(answer)
