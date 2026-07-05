from .env import Env


if __name__ == "__main__":
    env = Env()
    print("smartenv is ready")
    print(f"Loaded dotenv from: {env.dotenv_path}")
