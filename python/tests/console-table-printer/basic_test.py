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
