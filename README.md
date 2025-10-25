# OVERVIEW

This project is a standalone web tool that allows users to quickly create a professional-looking resume. It features a nostalgic user interface inspired by the "Frutiger Aero" design aesthetic of the late 2000s and early 2010s, characterized by glossy elements, gradients, and a clean, centered layout.

The application is entirely stateless—it does not require user accounts or a database to store personal information. All data entered by the user is used solely to generate the PDF in real-time and is discarded immediately after.

# CORE TECHNOLOGIES

```mermaid
graph TD
    A[Docker Container] --> B[Python 3.11 Runtime];
    B --> C[Poetry];
    C --> D[Django & ReportLab];
    D --> E[Web Application Code];

```

## Backend

- Python
- Django

## PDF Generation

- ReportLab

## Frontend

- HTML5, Bootstrap 5

## Tooling

- Poetry

# VISUAL & FUNCTIONAL SHOWCASE
# THE USER INTERFACE

The web interface is designed to be simple, intuitive, and visually reminiscent of early 2010s web design.

## Centered Layout

The main content is centered in the browser window with empty space on the left and right, a common design pattern of that era.

## Classic Header & Footer

A distinct header contains the application title, and a simple footer provides copyright information.

## Frutiger Aero Aesthetic

The design incorporates glossy buttons, linear gradients in the header (blues and aquas), and a light, airy background color.

## Tabbed Navigation

The interface uses clean, simple tabs to switch between the "RESUME" form and the "ABOUT" page.

# FUNCTIONAL FLOW

1.  Fill the Form

On the RESUME tab, the user is presented with a straightforward form to enter their personal details, contact information, education, work experience, and skills.

2.  Generate PDF

Upon clicking the "Generate PDF Resume" button, the form data is securely sent to the Django backend.

3.  On-the-Fly PDF Creation

The server uses the ReportLab library to dynamically construct a PDF document. It arranges the user's information into a clean, well-structured resume layout with styled headers and sections.

4.  Automatic Download

The newly created PDF is immediately sent back to the user's browser as a file download, named `resume_[LastName].pdf`. No data is ever saved on the server.

# GETTING STARTED

Follow these instructions to get the project running on your local machine for development and testing purposes.

# PREREQUISITES

You will need the following tools installed on your system
- [Python](https://www.python.org/downloads/) (version 3.11 or newer)
- [Poetry](https://python-poetry.org/docs/#installation) for managing project dependencies.
- `pyenv` (optional, but recommended for managing Python versions).

# INSTALLATION & SETUP

1.  Clone the repository

    ```bash
    git clone <TODO_FILL_GITHUB_REPO>
    cd resume-generator
    ```

2.  Install dependencies
    Poetry will read the `pyproject.toml` file, create a virtual environment, and install all required packages.

    ```bash
    poetry install
    ```

3.  Apply initial Django migrations
    Although this project doesn't store user data, Django requires its own internal database tables to be set up.

    ```bash
    poetry run python manage.py migrate
    ```

4.  Run the development server
    This command starts the web server.

    ```bash
    poetry run python manage.py runserver
    ```

    > Note for WSL & Docker Users
    > If you are running this project inside WSL (Windows Subsystem for Linux), Docker, or any other virtualized environment, you must use the following command to make the server accessible from your host machine's browser

    > ```bash
    > poetry run python manage.py runserver 0.0.0.0:8000
    > ```

5.  Access the application
    Open your web browser and navigate to
    [http://127.0.0.1:8000/](http://127.0.0.1:8000/) or [http://localhost:8000/](http://localhost:8000/)

You should now see the Resume Generator web application running
