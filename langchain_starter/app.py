from dotenv import load_dotenv
load_dotenv()

from chains.basic_chain import run_basic_chain

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        response = run_basic_chain(user_input)
        print("AI:", response)

