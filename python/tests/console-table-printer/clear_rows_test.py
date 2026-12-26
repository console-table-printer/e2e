from console_table_printer import Table


class TestConsoleTablePrinterPythonClearRowsFeatureTests:
    def test_should_clear_rows_and_return_the_table_for_chaining(self):
        table = Table({
            "columns": [
                {"name": "id", "title": "ID"},
                {"name": "name", "title": "Name"},
            ],
        })

        table.add_rows([
            {"id": 1, "name": "Removed row"},
            {"id": 2, "name": "Also removed"},
        ])

        result: Table = table.clear_rows()
        result.add_row({"id": 3, "name": "Replacement row"})

        output = table.render()
        table.print_table()

        assert result is table
        assert "Replacement row" in output
        assert "Removed row" not in output
        assert "Also removed" not in output

    def test_should_preserve_column_options_after_clearing_rows(self):
        table = Table({
            "columns": [
                {"name": "item", "alignment": "left"},
                {
                    "name": "price",
                    "alignment": "right",
                    "transform": lambda value: f"${float(value):.2f}",
                },
            ],
        })

        table.add_row({"item": "Old coffee", "price": 3})
        table.clear_rows().add_row({"item": "Tea", "price": 2.5})

        output = table.render()
        table.print_table()

        assert "Tea" in output
        assert "$2.50" in output
        assert "Old coffee" not in output
        assert "$3.00" not in output
