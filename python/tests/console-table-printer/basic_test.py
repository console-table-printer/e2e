import re

from console_table_printer import Table, print_table, render_table


def plain(text):
    # output is colored by default since 0.2.0
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def test_simple_table():
    t = Table()
    t.add_row({"index": 1, "text": "Hello", "value": 100})
    t.add_row({"index": 2, "text": "World", "value": 200})
    assert plain(t.render()) == "\n".join([
        "┌───────┬───────┬───────┐",
        "│ index │  text │ value │",
        "├───────┼───────┼───────┤",
        "│     1 │ Hello │   100 │",
        "│     2 │ World │   200 │",
        "└───────┴───────┴───────┘",
    ])


def test_rows_in_constructor_and_add_rows():
    rows = [{"item": "Pizza", "price": 12.99}, {"item": "Ramen", "price": 15.99}]
    assert Table({"rows": rows}).render() == Table().add_rows(rows).render()


def test_mixed_values_and_missing_cells():
    out = plain(render_table([{"count": 7, "ready": True}, {"missing": None}])).split("\n")
    assert out[1] == "│ count │ ready │ missing │"
    assert out[3] == "│     7 │  True │         │"
    assert out[4] == "│       │       │         │"


def test_print_table(capsys):
    rows = [{"id": 1, "task": "Fix login bug"}]
    print_table(rows)
    Table({"rows": rows}).print_table()
    out = capsys.readouterr().out
    assert out == render_table(rows) + "\n" + render_table(rows) + "\n"


class TestConsoleTablePrinterPythonBasicTests:
    def test_should_be_properly_typed_and_importable(self):
        # Verify that the Table class exists and is a constructor
        assert isinstance(Table, type)

        # Create a table with Python type checking
        p = Table()
        assert isinstance(p, Table)

    def test_should_create_a_table_with_columns(self):
        p = Table({
            "columns": [
                {"name": "index", "alignment": "left"},
                {"name": "text", "alignment": "right"},
            ],
        })

        assert isinstance(p, Table)

    def test_should_add_rows_to_a_table(self):
        p = Table()

        # Add a single row with type checking
        p.add_row({"index": 1, "text": "Sample text"})

        # Add multiple rows with type checking
        p.add_rows([
            {"index": 2, "text": "More text"},
            {"index": 3, "text": "Even more text"},
        ])

        # The test passes if no Python errors occur
        assert True

    def test_should_create_a_table_with_configuration(self):
        # Create a typed configuration object
        config = {
            "title": "Test Table",
            "columns": [
                {"name": "id", "title": "ID", "alignment": "left"},
                {"name": "name", "title": "Name", "alignment": "right"},
            ],
            "sort": lambda row1, row2: row1["id"] - row2["id"],
        }

        p = Table(config)
        p.add_rows([
            {"id": 3, "name": "Charlie"},
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
        ])

        # The test passes if no Python errors occur
        assert True

    def test_should_create_a_table_with_color_options(self):
        p = Table()

        # Add rows with color options
        p.add_rows([
            {"index": 1, "text": "Red text", "color": "red"},
            {"index": 2, "text": "Green text", "color": "green"},
            {"index": 3, "text": "Blue text", "color": "blue"},
        ])

        # The test passes if no Python errors occur
        assert True
