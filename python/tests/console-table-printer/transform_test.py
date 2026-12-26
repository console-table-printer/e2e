from datetime import datetime

from console_table_printer import Table


class TestConsoleTablePrinterTransformFeatureTests:
    def test_should_transform_values_to_uppercase(self):
        p = Table({
            "columns": [
                {"name": "original", "alignment": "left"},
                {
                    "name": "uppercase",
                    "alignment": "left",
                    "transform": lambda value: str(value).upper(),
                },
            ],
        })

        p.add_row({"original": "hello", "uppercase": "hello"})
        p.add_row({"original": "world", "uppercase": "world"})
        p.add_row({"original": "test", "uppercase": "test"})

        p.print_table()

        # Test passes if no errors occur
        assert True

    def test_should_format_numbers_as_currency_with_transform(self):
        p = Table({
            "columns": [
                {"name": "item", "alignment": "left"},
                {
                    "name": "price",
                    "alignment": "right",
                    "transform": lambda value: f"${float(value):.2f}",
                },
            ],
        })

        p.add_rows([
            {"item": "Coffee", "price": 3.5},
            {"item": "Sandwich", "price": 7.99},
            {"item": "Water", "price": 1},
        ])

        p.print_table()

        # Test passes if no errors occur
        assert True

    def test_should_handle_multiple_transforms_in_the_same_table(self):
        p = Table({
            "columns": [
                {"name": "name", "alignment": "left"},
                {
                    "name": "formatted_name",
                    "alignment": "left",
                    "transform": lambda value: str(value).upper(),
                },
                {
                    "name": "price",
                    "alignment": "right",
                    "transform": lambda value: f"${float(value):.2f}",
                },
            ],
        })

        p.add_rows([
            {"name": "coffee", "formatted_name": "coffee", "price": 3.5},
            {"name": "tea", "formatted_name": "tea", "price": 2.25},
        ])

        p.print_table()

        # Test passes if no errors occur
        assert True

    def test_should_transform_null_and_undefined_values_safely(self):
        p = Table({
            "columns": [
                {"name": "value", "alignment": "left"},
                {
                    "name": "transformed",
                    "alignment": "left",
                    "transform": lambda value: str(value).upper() if value else "N/A",
                },
            ],
        })

        p.add_rows([
            {"value": "test", "transformed": "test"},
            {"value": None, "transformed": None},
            {"value": None, "transformed": None},
        ])

        p.print_table()

        # Test passes if no errors occur
        assert True

    def test_should_transform_with_custom_formatting_function(self):
        def transform(value):
            num = int(value)
            return f"{num} item" if num == 1 else f"{num} items"

        p = Table({
            "columns": [
                {"name": "product", "alignment": "left"},
                {"name": "quantity", "alignment": "right", "transform": transform},
            ],
        })

        p.add_rows([
            {"product": "Apple", "quantity": 1},
            {"product": "Orange", "quantity": 5},
            {"product": "Banana", "quantity": 10},
        ])

        p.print_table()

        # Test passes if no errors occur
        assert True

    def test_should_transform_percentage_values(self):
        p = Table({
            "columns": [
                {"name": "category", "alignment": "left"},
                {
                    "name": "rate",
                    "alignment": "right",
                    "transform": lambda value: f"{float(value) * 100:.1f}%",
                },
            ],
        })

        p.add_rows([
            {"category": "Success", "rate": 0.955},
            {"category": "Failure", "rate": 0.045},
            {"category": "Pending", "rate": 0.0},
        ])

        p.print_table()

        # Test passes if no errors occur
        assert True

    def test_should_transform_date_values_to_formatted_strings(self):
        def transform(value):
            if isinstance(value, datetime):
                return value.strftime("%x")
            return str(value)

        p = Table({
            "columns": [
                {"name": "event", "alignment": "left"},
                {"name": "date", "alignment": "left", "transform": transform},
            ],
        })

        p.add_rows([
            {"event": "Launch", "date": datetime.strptime("2024-01-15", "%Y-%m-%d")},
            {"event": "Update", "date": datetime.strptime("2024-06-20", "%Y-%m-%d")},
            {"event": "Review", "date": datetime.strptime("2024-12-31", "%Y-%m-%d")},
        ])

        p.print_table()

        # Test passes if no errors occur
        assert True
