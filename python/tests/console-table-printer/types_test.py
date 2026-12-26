from console_table_printer import Table


class TestConsoleTablePrinterPythonExports:
    def test_should_export_table_class_with_correct_type(self):
        # Test instantiation with Python types
        table: Table = Table()
        assert isinstance(table, Table)

        # Test with basic config
        config_table: Table = Table({"title": "Test Table"})
        assert isinstance(config_table, Table)

    def test_should_have_correct_table_methods(self):
        table = Table()

        # Check that the Table class has the expected methods
        assert callable(table.add_row)
        assert callable(table.add_rows)
        assert callable(table.clear_rows)
        assert callable(table.print_table)

        # Test the methods
        table.add_row({"id": 1, "name": "Test"})
        table.add_rows([
            {"id": 2, "name": "Test 2"},
            {"id": 3, "name": "Test 3"},
        ])
        result: Table = table.clear_rows()
        assert result is table

        # If this runs, the types are correct
        assert True
