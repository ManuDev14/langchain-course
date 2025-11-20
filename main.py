import dotenv
import os

dotenv.load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

def main():
    print(DEEPSEEK_API_KEY)


if __name__ == "__main__":
    main()
