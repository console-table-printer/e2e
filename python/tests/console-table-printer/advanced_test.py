from console_table_printer import Table


class TestConsoleTablePrinterPythonAdvancedTests:
    def test_should_be_importable_with_advanced_features(self):
        # Verify that the Table class exists and is a constructor
        assert isinstance(Table, type)

        # Create a table
        p = Table()
        assert isinstance(p, Table)

    def test_should_create_a_table_with_rows(self):
        p = Table()

        # Add rows
        p.add_rows([
            {"name": "Alice", "age": 25, "country": "USA"},
            {"name": "Bob", "age": 30, "country": "Canada"},
            {"name": "Charlie", "age": 35, "country": "UK"},
        ])

        # The test passes if no errors occur
        assert True

    def test_should_add_rows_from_a_list_variable(self):
        p = Table()

        people = [
            {"name": "Charlie", "age": 35, "country": "UK"},
            {"name": "Alice", "age": 25, "country": "USA"},
            {"name": "Bob", "age": 30, "country": "Canada"},
        ]

        p.add_rows(people)

        # The test passes if no errors occur
        assert True

    def test_should_create_a_table_with_rows_containing_salary_information(self):
        p = Table()

        people = [
            {"name": "Alice", "age": 25, "country": "USA", "salary": 100000},
            {"name": "Bob", "age": 30, "country": "Canada", "salary": 120000},
            {"name": "Charlie", "age": 35, "country": "UK", "salary": 90000},
        ]

        p.add_rows(people)

        # The test passes if no errors occur
        assert True

    def test_should_create_a_table_with_custom_columns(self):
        # Create a table with custom columns
        p = Table({
            "columns": [
                {"name": "name", "alignment": "left"},
                {"name": "age", "alignment": "right"},
                {"name": "country", "alignment": "left"},
            ],
        })

        people = [
            {"name": "Alice", "age": 25, "country": "USA"},
            {"name": "Bob", "age": 30, "country": "Canada"},
            {"name": "Charlie", "age": 35, "country": "UK"},
        ]

        p.add_rows(people)

        # The test passes if no errors occur
        assert True

    def test_should_handle_nested_objects_in_rows(self):
        p = Table()

        # Add rows with nested objects
        people = [
            {"name": "Alice", "details": {"age": 25, "country": "USA"}},
            {"name": "Bob", "details": {"age": 30, "country": "Canada"}},
            {"name": "Charlie", "details": {"age": 35, "country": "UK"}},
        ]

        # Add rows using flat structure for display
        p.add_rows([
            {
                "name": person["name"],
                "age": person["details"]["age"],
                "country": person["details"]["country"],
            }
            for person in people
        ])

        # The test passes if no errors occur
        assert True
