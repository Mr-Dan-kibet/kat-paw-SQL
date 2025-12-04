# 🐱 KATPAW Management System 🐾

A command-line application for managing cat adoptions, built with Python and SQLAlchemy. This system helps animal shelters track cats, owners, breeds, and adoption records efficiently.

##  Table of Contents
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Database Schema](#database-schema)
- [File Descriptions](#file-descriptions)
- [Technologies Used](#technologies-used)

---

## (i). Features

- **Breed Management**: Add, view, update, delete, and search cat breeds
- **Cat Management**: Maintain comprehensive cat records with details like name, gender, date of birth, and breed
- **Owner Management**: Track potential and current cat owners with family information
- **Adoption Tracking**: Record and monitor adoption status and history
- **Search Functionality**: Find records by name, gender, breed, residence, and status
- **Data Validation**: Input validation to ensure data integrity
- **Beautiful Table Display**: Clean, formatted output using tabulate

---

## (ii). Project Structure

```
FINAL_PROJECT/
│
├── alembic/                    # Database migration files
│   ├── versions/               # Migration version history
│   └── env.py                  # Alembic environment configuration
│
├── db/                         # SQLite database storage
│   └── katpaw.db              # Main database file
│
├── lib/                        # Main application code
│   ├── models/                 # SQLAlchemy model definitions
│   │   ├── __init__.py
│   │   ├── base.py            # Base declarative class
│   │   ├── breeds.py          # Breed model
│   │   ├── cats.py            # Cat model
│   │   ├── owners.py          # Owner model
│   │   └── adoptions.py       # Adoption model
│   │
│   ├── cli.py                 # Command-line interface
│   ├── helpers.py             # Display helper functions
│   ├── main.py                # Database configuration
│   └── seed.py                # Database seeding script
│
├── alembic.ini                # Alembic configuration
├── Pipfile                    # Pipenv dependencies
├── Pipfile.lock              # Locked dependency versions
└── README.md                 # This file
```

---

## (iii). Installation

### Prerequisites
- Python 3.8 or higher
- pipenv (for dependency management)

### Setup Steps

1. **Clone the repository** (or navigate to your project folder):
   ```bash
   cd FINAL_PROJECT
   ```

2. **Install dependencies**:
   ```bash
   pipenv install
   ```

3. **Activate the virtual environment**:
   ```bash
   pipenv shell
   ```

4. **Initialize the database** (if not already created):
   ```bash
   alembic upgrade head
   ```

5. **Seed the database** with sample data (optional):
   ```bash
   cd lib
   python seed.py
   cd ..
   ```

---

## (iv) Usage

### Starting the Application

From the project root directory, run:
```bash
python -m lib.cli
```

### Main Menu Options

The application presents a user-friendly menu system:

```
========================
KATPAW MANAGEMENT SYSTEM
========================

1. Manage Breeds
2. Manage Cats
3. Manage Owners
4. Manage Adoptions
5. Exit
```

### Example Workflows

#### Adding a New Cat
1. Select `2. Manage Cats`
2. Select `2. Add Cat`
3. Enter cat details:
   - Name: "Whiskers"
   - Gender: "Female"
   - Date of birth: "2023-05-15" (or press Enter to skip)
   - Breed ID: 1

#### Recording an Adoption
1. Select `4. Manage Adoptions`
2. Select `2. Add Adoption`
3. Enter adoption details:
   - Cat ID: 1
   - Owner ID: 1
   - Date adopted: "2024-12-01"
   - Status: "Active"

#### Searching for Cats by Breed
1. Select `2. Manage Cats`
2. Select `7. Search Cat by Breed`
3. Enter breed ID: 1

---

## (v) Database Schema

### Tables

**breeds**
- `id`: Primary key
- `name`: Breed name (e.g., "Siamese", "Persian")

**cats**
- `id`: Primary key
- `cat_name`: Cat's name
- `gender`: Male/Female
- `date_of_birth`: Birth date (optional)
- `breed_id`: Foreign key to breeds table

**owners**
- `id`: Primary key
- `owner_name`: Owner's full name
- `date_of_birth`: Birth date (optional)
- `family_type`: Single/Couple/Family
- `family_size`: Number of family members
- `residence`: Address or location

**adoptions**
- `id`: Primary key
- `cat_id`: Foreign key to cats table
- `owner_id`: Foreign key to owners table
- `date_adopted`: Adoption date
- `status`: Active/Pending/Completed

### Relationships
- One breed can have many cats (one-to-many)
- One cat can have many adoption records (one-to-many)
- One owner can have many adoption records (one-to-many)

---

## (vi) File Descriptions

### Core Application Files

#### `cli.py` - Command Line Interface
The heart of the application. Contains all menu systems and user interaction logic:
- **`main_menu()`**: Primary application entry point with options for all management modules
- **`breeds_menu()`**: Complete CRUD operations for cat breeds
- **`cats_menu()`**: Manages cat records with advanced search capabilities
- **`owners_menu()`**: Handles owner information and queries
- **`adoptions_menu()`**: Tracks adoption records and relationships

Each menu function creates its own database session, handles user input validation, formats dates correctly, and provides helpful error messages. The menus support operations like create, read, update, delete, and search with various filters.

#### `helpers.py` - Display Utilities
Contains helper functions for formatting output:
- **`print_header(title)`**: Creates formatted section headers with border decorations
- **`display_table(rows, headers)`**: Uses the `tabulate` library to display data in clean, organized tables with fancy grid formatting

#### `main.py` - Database Configuration
Sets up the SQLAlchemy engine and session management:
- Configures SQLite database connection with the path to `db/katpaw.db`
- Creates the `Session` factory used throughout the application
- Defines `init_db()` function to initialize database schema
- Sets `echo=False` for cleaner console output (change to `True` for debugging SQL queries)

#### `seed.py` - Database Seeding
Populates the database with sample data for testing:
- Creates sample breeds (Siamese, Persian, Maine Coon)
- Adds example cats with different attributes
- Creates sample owners with varied family types
- Records initial adoption data

### Model Files

#### `models/base.py`
Contains the SQLAlchemy declarative base class that all models inherit from.

#### `models/breeds.py` - Breed Model
Defines the `Breed` class with:
- Table structure and columns
- Relationship to cats
- Class methods: `create()`, `get_all()`, `get_by_id()`, `update()`, `delete()`, `find_by_name()`
- Error handling with try-except blocks and session rollbacks

#### `models/cats.py` - Cat Model
Defines the `Cat` class with:
- Attributes: name, gender, date of birth, breed relationship
- Relationships to breeds and adoptions
- Class methods for CRUD operations
- Search methods: by name, gender, and breed
- Comprehensive error handling

#### `models/owners.py` - Owner Model
Defines the `Owner` class with:
- Owner information fields including family details
- Relationship to adoptions
- Full CRUD operation methods
- Search capabilities by name and residence
- Proper session management

#### `models/adoptions.py` - Adoption Model
Defines the `Adoption` class with:
- Links between cats and owners
- Adoption date and status tracking
- Relationships to both cats and owners
- Methods to list adoptions by owner or cat
- Status-based search functionality

### Key Design Patterns

All model files follow consistent patterns:
- **Session Management**: All methods accept `session` as a parameter to avoid circular imports
- **Error Handling**: Try-except blocks with rollback on errors
- **Class Methods**: Use `@classmethod` decorator for operations that don't require an instance
- **Modern SQLAlchemy**: Uses `session.get(cls, id)` instead of deprecated `query().get(id)`

---

## (vii) Technologies Used

- **Python 3.8+**: Core programming language
- **SQLAlchemy**: ORM (Object-Relational Mapping) for database operations
- **Alembic**: Database migration management
- **SQLite**: Lightweight embedded database
- **Tabulate**: Pretty-printing of tabular data
- **Pipenv**: Dependency and virtual environment management

---

## (viii) Future Enhancements

Potential features for future versions:
- Export adoption records to CSV/PDF
- Email notifications for adoption updates
- Medical history tracking for cats
- Photo uploads for cats
- Advanced filtering and reporting
- Web interface using Flask or Django
- API endpoints for external integrations

---

## (ix) Troubleshooting

### Common Issues

**"No module named 'lib'" error:**
- Make sure you're running commands from the project root: `FINAL_PROJECT/`
- Use `python -m lib.cli` instead of `python cli.py`

**Database errors:**
- Ensure `alembic upgrade head` has been run
- Check that `db/` directory exists
- Verify no other process is using the database file

**Import errors in seed.py:**
- Run seed.py from inside the `lib/` directory: `cd lib && python seed.py`

---

## (x) Contributing

Feel free to fork this project and submit pull requests with improvements!

---

## (xi) Contact

For questions or feedback, please reach out to the project maintainer.

---

## 📜 License

This project is open source and available for educational purposes.

---

**Made with ❤️ for animal shelters and cat lovers everywhere!** 🐾