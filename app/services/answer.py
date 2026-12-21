from app.core.enums import Role
from app.prompts.system import SYSTEM_PROMPT
from app.providers.llm import LLMProvider
from app.repositories.clinic_info import ClinicInfoRepository


class AnswerService:
    def __init__(self, llm: LLMProvider, clinic_info: ClinicInfoRepository):
        self.llm = llm
        self.clinic_info = clinic_info

    def answer(self, question: str) -> str:
        messages = [
            {"role": Role.SYSTEM, "content": f"{SYSTEM_PROMPT}\n\n{self.clinic_info.read()}"},
            {"role": Role.USER, "content": question},
        ]
        return self.llm.chat(messages)
