import logging

from app.core.config import Settings
from app.providers.llm import LLMProvider
from app.repositories.clinic_info import ClinicInfoRepository
from app.services.answer import AnswerService


def main():
    settings = Settings()
    logging.basicConfig(level=settings.LOG_LEVEL, format="%(asctime)s %(levelname)s %(message)s")
    service = AnswerService(LLMProvider(settings), ClinicInfoRepository(settings.CLINIC_INFO_PATH))

    print("Ask about the clinic (type exit to stop)")
    while (question := input("> ").strip()) != "exit":
        if not question:
            continue
        try:
            print(service.answer(question))
        except Exception as error:  # the app keeps running if the model fails
            logging.error("Question failed: %s", type(error).__name__)
            print("The assistant is not available right now.")


if __name__ == "__main__":
    main()
