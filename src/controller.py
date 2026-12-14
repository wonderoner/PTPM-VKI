from converter import Converter
from database import Database


class Controller:
    def __init__(self, db: Database, ui, external_service):
        self.db = db
        self.ui = ui
        self.external_service = external_service

    def execute(self) -> int:
        x = self.ui.get_input()
        cached_result = self.db.get_data(x)

        if cached_result is not None:
            result = cached_result
        else:
            result = Converter.do(x)
            self.db.add_data(x, result)

        self.external_service.send_result(f"Для {x} результат: {result}")
        return result