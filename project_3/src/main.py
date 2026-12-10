"""Entry Point for Expenses Application."""

import yaml
from argparse import ArgumentParser
from ui.cli_user_interface import CliUserInterface


def main():
    args = configure_and_parse_commandline_arguments()

    if args.configfile:
        config = None
        with open(args.configfile, 'r') as f:
            config = yaml.load(f.read(), Loader=yaml.SafeLoader)

        cli_ui = CliUserInterface(config)
        cli_ui.start()


def configure_and_parse_commandline_arguments():
    """Configure and parse command-line arguments."""
    parser = ArgumentParser(
        prog='main.py',
        description='Start Expenses Application from Configuration File',
        epilog='POC: Maha Noor')

    parser.add_argument('-c','--configfile',
                        help="Configuration file to load.",
                        required=True)
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    main()