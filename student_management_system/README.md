# Student Management System

This project is a Student Management System built using Python and MySQL. It allows users to manage student records through a command-line interface (CLI). The system supports CRUD (Create, Read, Update, Delete) operations for student records.

## Features

- Add new student records
- View all student records
- Update existing student information
- Delete student records

## Project Structure

```
student_management_system
├── src
│   ├── main.py          # Entry point of the application
│   ├── cli.py           # Command-line interface for user interaction
│   ├── db.py            # Database connection and table creation
│   ├── models.py        # Student model definition
│   ├── repository.py     # CRUD operations for student records
│   ├── services.py      # Business logic for student management
│   └── config.py        # Configuration settings
├── tests
│   └── test_students.py  # Unit tests for the system
├── requirements.txt      # Project dependencies
├── .gitignore            # Files to ignore in version control
└── README.md             # Project documentation
```

## Requirements

To run this project, you need to have Python and MySQL installed. Additionally, you will need the following Python package:

- `mysql-connector-python`

You can install the required packages using the following command:

```
pip install -r requirements.txt
```

## Setup Instructions

1. Clone the repository to your local machine.
2. Create a MySQL database for the student management system.
3. Update the database connection parameters in `src/config.py`.
4. Run the `src/db.py` file to create the necessary tables in the database.
5. Start the application by running `src/main.py`.

## Usage

Once the application is running, you will be presented with a command-line menu. Follow the prompts to manage student records.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License.