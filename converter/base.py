from abc import ABC, abstractmethod

class BaseConverter(ABC):
    def __init__(self, source_name: str = ""):
        self.source_name = source_name

    @abstractmethod
    def convert(self, file_path: str) -> list[dict]:
        pass
