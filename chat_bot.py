def bot(mensage):
    answer = 'bot: Olá, como posso ajudar?'
    return answer

def main():
    user_input = input("Pergunte algo: ")
    bot_answer = bot(user_input)
    print(bot_answer)


if __name__ == "__main__":
    main()
