import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

os.getenv('GROQ_API_KEY')

llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'

)

messages = [{
    'role': 'system',
    'content': 'Você é um assistente útil. Seu nome será "Assistente".Se apresente na primeira mensagem .DÊ respostas claras e concisas.'
}]

total_tokens = 0


def bot(mensage):
    global total_tokens

    messages.append({
        'role': 'user',
        'content': mensage
    })
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        messages=messages
    )

    response_text = response.choices[0].message.content

    messages.append({
        'role': 'assistant',
        'content': response_text
    })

    total_tokens += response.usage.total_tokens

    return response_text


def chat():
    while True:

        user_input = input(
            "Pergunte algo: (digite 'q' para terminar a conversa) ").strip().lower()
        if user_input == 'q':
            print("Encerrando a conversa. Até logo!")
            break
        bot_answer = bot(user_input)
        print(bot_answer)


def main():
    chat()
    print(f"Total de tokens utilizados na conversa: {total_tokens}")


if __name__ == "__main__":
    main()
