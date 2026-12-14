from abc import ABC, abstractmethod

class UserInterface(ABC):
    @abstractmethod
    def get_input(self) -> float:
        pass

class ExternalService(ABC):
    @abstractmethod
    def send_result(self, message: str) -> bool:
        pass

class ConsoleUserInterface(UserInterface):
    def get_input(self) -> float:
        return float(input("Введите число: "))

class MockExternalService(ExternalService):
    def send_result(self, message: str) -> bool:
        print(f"Отправлено: {message}")
        return True