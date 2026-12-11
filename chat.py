from ollama import chat
import json, os
from tools import save_wins

PATH = 'history.json'

# Creating long term memory
if os.path.exists(PATH):
    messages = json.load(open(PATH))
else:
    messages = [] # it stores the convo history

while True:
    question = input('You: ')

    if question == '/endchat':
        break

    messages.append({'role':'user', 'content':question})

    response = chat(
        model='qwen3.5:4b',
        messages=messages,
        think = False,
        tools=[save_wins]
    )
    print(response.message.tool_calls) # debug; see tool requests
    answer = response.message.content
    print('AI: ', answer)

    messages.append({'role':'assistant', 'content':answer})

    # Saving after every answer
    json.dump(messages, open('history.json', 'w'))