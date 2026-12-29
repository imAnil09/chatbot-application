from app.core.config import settings


def main():
    print("Application:", settings.app_name)
    print("Environment:", settings.app_env)
    print("Model:", settings.llm_model)
    print("Timeout:", settings.llm_timeout)
    print("API Key configured:", bool(settings.groq_api_key))


if __name__ == "__main__":
    main()
