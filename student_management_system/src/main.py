# Contents of /student_management_system/student_management_system/src/main.py

import sys
from .cli import CLI

def main():
    cli = CLI()
    cli.run()

if __name__ == "__main__":
    main()
