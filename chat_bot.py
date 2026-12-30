import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

os.getenv('GROQ_API_KEY')


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'

        )

        self.messages = [{
            'role': 'system',
            'content': 'Você é um assistente útil. Seu nome será "Assistente".Se apresente na primeira mensagem .DÊ respostas claras e concisas.'
        }]

        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def bot(self, mensage):

        self.messages.append({
            'role': 'user',
            'content': mensage
        })
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=self.messages
        )

        response_text = response.choices[0].message.content

        self.messages.append({
            'role': 'assistant',
            'content': response_text
        })

        self.total_tokens += response.usage.total_tokens
        self.input_tokens += response.usage.prompt_tokens
        self.output_tokens += response.usage.completion_tokens

        return response_text

    def chat(self):
        while True:

            user_input = input(
                "Pergunte algo: (digite 'q' para terminar a conversa) ").strip().lower()
            if user_input == 'q':
                print("Encerrando a conversa. Até logo!")
                break
            bot_answer = self.bot(user_input)
            print(bot_answer)

    def report(self):
        for message in self.messages:
            print(message)

        print(f"Total de tokens utilizados na conversa: {self.total_tokens}")
        print(
            f"Total gastos em tokens: $ {(self.input_tokens * 0.05 + self.output_tokens * 0.08)/1000000}")


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == "__main__":
    main()
