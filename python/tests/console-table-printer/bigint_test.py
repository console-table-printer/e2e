from console_table_printer import Table

PRECISE_BIGINT = 9007199254740993
BIGINT_VALUES = [0, -1, PRECISE_BIGINT, 2**64]


class TestConsoleTablePrinterBigIntInput:
    def test_renders_raw_bigint_values_without_manual_string_conversion(self):
        table = Table()

        table.add_rows(
            [{"index": index, "value": value} for index, value in enumerate(BIGINT_VALUES)]
        )

        output = table.render()
        table.print_table()
        for value in BIGINT_VALUES:
            assert str(value) in output
        assert "9007199254740992" not in output

    def test_prints_raw_bigint_values_in_the_table(self, capsys):
        table = Table()

        table.add_rows(
            [{"index": index, "value": value} for index, value in enumerate(BIGINT_VALUES)]
        )

        table.print_table()

        printed_table = capsys.readouterr().out

        for value in BIGINT_VALUES:
            assert str(value) in printed_table

    def test_supports_a_column_literally_named_bigint(self):
        table = Table()

        table.add_row({"Bigint": PRECISE_BIGINT, "label": "precise"})

        table.print_table()
        output = table.render()

        assert str(PRECISE_BIGINT) in output
        assert "precise" in output

    def test_still_renders_bigint_values_when_callers_provide_strings(self):
        table = Table()

        table.add_rows(
            [{"index": index, "value": str(value)} for index, value in enumerate(BIGINT_VALUES)]
        )

        output = table.render()
        table.print_table()

        for value in BIGINT_VALUES:
            assert str(value) in output
