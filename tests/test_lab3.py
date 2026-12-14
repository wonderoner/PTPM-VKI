import unittest
import sys
import os
from unittest.mock import MagicMock

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from converter import Converter
from database import Database
from controller import Controller


class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.db = Database()

    def test_controller_caches_result(self):
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = 50.5
        mock_ext = MagicMock()

        controller = Controller(self.db, mock_ui, mock_ext)

        result1 = controller.execute()
        self.assertEqual(result1, 50)

        result2 = controller.execute()
        self.assertEqual(result2, 50)

        self.assertEqual(mock_ext.send_result.call_count, 2)

    def test_controller_exception_handling(self):
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = 0.0
        mock_ext = MagicMock()

        controller = Controller(self.db, mock_ui, mock_ext)

        with self.assertRaises(ValueError):
            controller.execute()

    def test_full_cycle_with_db(self):
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = -15.7
        mock_ext = MagicMock()

        controller = Controller(self.db, mock_ui, mock_ext)
        controller.execute()

        self.assertEqual(self.db.get_data(-15.7), -20)

        self.db.delete_data(-15.7)
        self.assertIsNone(self.db.get_data(-15.7))


class TestUnitsWithMocks(unittest.TestCase):

    def test_database_operations(self):
        db = Database()
        db.add_data(10.5, 10)
        self.assertEqual(db.get_data(10.5), 10)
        self.assertIsNone(db.get_data(99.9))

    def test_ui_mock(self):
        mock_db = MagicMock()
        mock_ui = MagicMock()
        mock_ui.get_input.return_value = 100.7
        mock_ext = MagicMock()

        controller = Controller(mock_db, mock_ui, mock_ext)
        mock_db.get_data.return_value = None

        controller.execute()

        mock_ui.get_input.assert_called_once()
        mock_ext.send_result.assert_called_once_with("Для 100.7 результат: 1000")


if __name__ == "__main__":
    unittest.main()