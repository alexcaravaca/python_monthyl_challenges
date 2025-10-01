# Monthly Challenges

A Django web application for managing and displaying monthly challenges. This project is designed to help users track and participate in various challenges each month.

## Features
- List of monthly challenges
- Detailed challenge pages
- Admin interface for managing challenges
- Static and template files for custom styling and layout

## Project Structure
```
db.sqlite3
manage.py
challenges/
    models.py
    views.py
    urls.py
    templates/
    static/
monthyl_challenges/
    settings.py
    urls.py
python_monthyl_challenges/
    static/
    templates/
```

## Getting Started

### Prerequisites
- Python 3.8+
- Django 4.x

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/alexcaravaca/python_monthyl_challenges.git
   cd python_monthyl_challenges
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Apply migrations:
   ```bash
   python manage.py migrate
   ```
4. Run the development server:
   ```bash
   python manage.py runserver
   ```

### Usage
- Access the app at `http://127.0.0.1:8000/`
- Explore monthly challenges and participate
- Admin interface available at `/admin/`

## Folder Overview
- `challenges/`: Main app for challenges logic, models, views, templates, and static files
- `monthyl_challenges/`: Project configuration and URLs
- `python_monthyl_challenges/`: Additional static and template files

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License
This project is licensed under the MIT License.
