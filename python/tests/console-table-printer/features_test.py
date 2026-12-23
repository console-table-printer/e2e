"""Features added in 0.2.0."""

from console_table_printer import ALIGNMENT, COLOR, Table, print_table, render_table

NO_COLORS = {"should_disable_colors": True}


def lines(table):
    return table.render().split("\n")


def test_title_and_column_options():
    t = Table({
        **NO_COLORS,
        "title": "Menu",
        "columns": [
            {"name": "item", "title": "Food", "alignment": "left"},
            {"name": "price", "min_len": 7, "alignment": "center",
             "transform": lambda v: "%.2f" % v},
        ],
    })
    t.add_row({"item": "Pizza", "price": 12})
    assert lines(t) == [
        "       Menu        ",
        "┌───────┬─────────┐",
        "│ Food  │  price  │",
        "├───────┼─────────┤",
        "│ Pizza │  12.00  │",
        "└───────┴─────────┘",
    ]


def test_max_len_wraps_text():
    t = Table({**NO_COLORS, "columns": [{"name": "t", "max_len": 5}]})
    t.add_row({"t": "Hello World"})
    assert lines(t)[3:-1] == ["│ Hello │", "│ World │"]


def test_add_columns_and_clear_rows():
    t = Table(NO_COLORS).add_column("a").add_columns(["b", {"name": "c", "title": "C"}])
    t.add_row({"a": 1, "b": 2, "c": 3}).clear_rows()
    assert lines(t) == [
        "┌───┬───┬───┐",
        "│ a │ b │ C │",
        "├───┼───┼───┤",
        "└───┴───┴───┘",
    ]


def test_sort_filter_and_computed_column():
    t = Table({
        **NO_COLORS,
        "sort": lambda a, b: a["n"] - b["n"],
        "filter": lambda row: row["n"] > 1,
        "computed_columns": [{"name": "double", "function": lambda row, i, rows: row["n"] * 2}],
        "rows": [{"n": 3}, {"n": 1}, {"n": 2}],
    })
    assert lines(t)[3:-1] == ["│ 2 │      4 │", "│ 3 │      6 │"]


def test_enabled_and_disabled_columns():
    rows = [{"a": 1, "b": 2, "c": 3}]
    enabled = render_table(rows, {**NO_COLORS, "enabled_columns": ["a", "b"]})
    disabled = render_table(rows, {**NO_COLORS, "disabled_columns": ["c"]})
    assert enabled == disabled
    assert enabled.split("\n")[1] == "│ a │ b │"


def test_row_separator():
    out = render_table([{"a": 1}, {"a": 2}], {**NO_COLORS, "row_separator": True})
    assert out.split("\n")[3:-1] == ["│ 1 │", "├───┤", "│ 2 │"]


def test_row_and_column_colors():
    t = Table({"columns": [{"name": "a", "color": "green"}, {"name": "b"}]})
    t.add_row({"a": "x", "b": "y"}, {"color": "red"})
    row = lines(t)[3]
    assert "\x1b[32mx\x1b[0m" in row
    assert "\x1b[31my\x1b[0m" in row


def test_custom_color_map():
    out = render_table([{"a": "x"}], {
        "color_map": {"pink": "\x1b[95m"},
        "default_column_options": {"color": "pink"},
    })
    assert "\x1b[95mx\x1b[0m" in out


def test_custom_style_and_char_length():
    out = render_table([{"a": "👍"}], {
        **NO_COLORS,
        "style": {"vertical": "║"},
        "char_length": {"👍": 2},
    })
    assert out.split("\n")[1] == "║  a ║"
    assert out.split("\n")[3] == "║ 👍 ║"


def test_print_table_with_options(capsys):
    print_table([{"a": 1}], NO_COLORS)
    assert capsys.readouterr().out == render_table([{"a": 1}], NO_COLORS) + "\n"


def test_exported_color_and_alignment():
    assert COLOR is not None
    assert ALIGNMENT is not None
