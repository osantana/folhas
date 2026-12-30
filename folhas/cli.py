import argparse

from folhas import grid, sheet, translator


def main(argv=None):
    _ = translator()
    parser = argparse.ArgumentParser(prog="folhas", description=_("Generate printable PDF sheets."))
    commands = parser.add_subparsers(dest="command", required=True)

    grid_parser = commands.add_parser("grid", help=_("A4 page with a 5 mm grid"))
    grid_parser.add_argument("output", help=_("PDF file to write"))

    sheet_parser = commands.add_parser("sheet", help=_("A4 landscape technical drawing sheet with a title block"))
    sheet_parser.add_argument("output", help=_("PDF file to write"))
    sheet_parser.add_argument("--title", default="", help=_("drawing title"))
    sheet_parser.add_argument("--sheet", default="", help=_("sheet number, e.g. 1/3"))
    sheet_parser.add_argument("--scale", default="", help=_("drawing scale, e.g. 1:2"))

    arguments = parser.parse_args(argv)
    if arguments.command == "grid":
        grid.render(arguments.output)
        return

    sheet.render(arguments.output, title=arguments.title, sheet=arguments.sheet, scale=arguments.scale)
