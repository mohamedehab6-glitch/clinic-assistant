from pathlib import Path


class ClinicInfoRepository:
    """Reads the clinic's information."""

    def __init__(self, path: Path):
        self.path = path

    def read(self) -> str:
        return self.path.read_text(encoding="utf-8")
