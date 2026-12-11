from ollama import chat

question = input('Ask: ') # Take input from user

response = chat(
    model = "qwen3.5:4b",
    messages=[{'role':'user', 'content':question}],
    think=False
)

print(response.message.content)