import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

os.getenv('GROQ_API_KEY')

llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'

)


def bot(mensage):
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        messages=[{
            'role': 'user',
            'content': mensage,
        }]
    )

    return response.choices[0].message.content


def main():
    user_input = input("Pergunte algo: ")
    bot_answer = bot(user_input)
    print(bot_answer)


if __name__ == "__main__":
    main()
