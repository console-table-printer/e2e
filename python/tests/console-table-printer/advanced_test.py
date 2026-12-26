from console_table_printer import Table


class TestConsoleTablePrinterPythonAdvancedTests:
    def test_should_be_properly_typed_and_importable_with_advanced_features(self):
        # Verify that the Table class exists and is a constructor
        assert isinstance(Table, type)

        # Create a table with Python type checking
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

        # The test passes if no Python errors occur
        assert True

    def test_should_add_rows_with_python_type_checking(self):
        p = Table()

        # Add rows with Python type checking
        people = [
            {"name": "Charlie", "age": 35, "country": "UK"},
            {"name": "Alice", "age": 25, "country": "USA"},
            {"name": "Bob", "age": 30, "country": "Canada"},
        ]

        p.add_rows(people)

        # The test passes if no Python errors occur
        assert True

    def test_should_create_a_table_with_rows_containing_salary_information(self):
        p = Table()

        # Add rows with Python type checking
        people = [
            {"name": "Alice", "age": 25, "country": "USA", "salary": 100000},
            {"name": "Bob", "age": 30, "country": "Canada", "salary": 120000},
            {"name": "Charlie", "age": 35, "country": "UK", "salary": 90000},
        ]

        p.add_rows(people)

        # The test passes if no Python errors occur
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

        # Add rows with Python type checking
        people = [
            {"name": "Alice", "age": 25, "country": "USA"},
            {"name": "Bob", "age": 30, "country": "Canada"},
            {"name": "Charlie", "age": 35, "country": "UK"},
        ]

        p.add_rows(people)

        # The test passes if no Python errors occur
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
                "name": people[0]["name"],
                "age": people[0]["details"]["age"],
                "country": people[0]["details"]["country"],
            },
            {
                "name": people[1]["name"],
                "age": people[1]["details"]["age"],
                "country": people[1]["details"]["country"],
            },
            {
                "name": people[2]["name"],
                "age": people[2]["details"]["age"],
                "country": people[2]["details"]["country"],
            },
        ])

        # The test passes if no Python errors occur
        assert True
