import openai
import config


last_model = 'gpt-3.5-turbo-0613'
current_model = 'gpt-3.5-turbo'

openai.api_key = config.API_KEY_OPENAI 
def chatgpt_request(content):
    chat_completion = openai.ChatCompletion.create(
        model=last_model, 
        messages=[{"role": "user", "content": content}]
    )
    #print(chat_completion.choices[0].message.content)
    return chat_completion.choices[0].message.content


