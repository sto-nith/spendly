# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** is a personal expense tracking web application built with Flask. Users can log expenses, view spending patterns by category, and manage their financial data.

This is a learning/teaching project with a step-by-step implementation structure. Some features are placeholders awaiting student implementation (see placeholder routes in `app.py`).

## Development Setup

### Initial Setup
```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
python app.py
# Server runs on http://localhost:5001
```

The app runs on **port 5001** (not the default 5000) to avoid conflicts.

## Architecture

### Tech Stack
- **Backend**: Flask 3.1.3 (Python web framework)
- **Database**: SQLite (not yet implemented - see `database/db.py`)
- **Frontend**: Jinja2 templates with vanilla JavaScript
- **Styling**: Custom CSS with CSS variables for theming
- **Testing**: pytest + pytest-flask

### Directory Structure

```
/templates/          - Jinja2 HTML templates
  base.html          - Base template with navbar, footer, and common structure
  landing.html       - Marketing landing page with hero, features, CTA sections
  register.html      - User registration form
  login.html         - User login form
  terms.html         - Terms and conditions page
  privacy.html       - Privacy policy page

/static/
  /css/
    style.css        - All application styles (variables, components, pages, responsive)
  /js/
    main.js          - Vanilla JavaScript (currently handles video modal)

/database/
  db.py              - Database utilities (not yet implemented by students)
  __init__.py        - Package marker

app.py               - Flask application with route definitions
```

### Key Architecture Decisions

**1. Template Inheritance**
- All pages extend `base.html` which provides:
  - Navbar with brand "Spendly" and navigation links
  - Footer with legal links and branding
  - Common `<head>` configuration (fonts, CSS, meta tags)
  - Blocks: `title`, `content`, `head`, `scripts`

**2. Single CSS File Architecture**
- All styles in `static/css/style.css`
- Organized by sections with comment headers (`/* --- */`)
- CSS custom properties in `:root` for theming (colors, fonts, spacing)
- Mobile-first approach with `@media` queries at the bottom

**3. Color Scheme & Design Tokens**
Variables defined in `:root`:
- `--ink` family: text colors (dark to light)
- `--paper` family: background colors
- `--accent`: primary green (`#1a472a`)
- `--accent-2`: secondary gold/orange (`#c17f24`)
- `--border`: neutral borders
- Fonts: `DM Serif Display` (headings), `DM Sans` (body)

**4. Component Patterns**
- **Buttons**: `.btn-primary` (dark/filled), `.btn-ghost` (outlined)
- **Forms**: `.form-group`, `.form-input`, `.form-label` styling
- **Hero Section**: Centered layout with badge, title, subtitle, actions, and mock dashboard visual
- **Modal**: `.modal` with overlay, used for video playback

**5. Legal Pages Pattern**
Both `terms.html` and `privacy.html` follow identical structure:
- `.legal-page` container
- `.legal-section` for each numbered section
- Includes "Last updated" date at top
- Match site's visual theme

## Database Schema (Planned)

Database setup is not yet implemented. When implementing `database/db.py`, it should contain:

- `get_db()` - Returns SQLite connection with `row_factory=sqlite3.Row` and foreign keys enabled
- `init_db()` - Creates tables using `CREATE TABLE IF NOT EXISTS`
- `seed_db()` - Inserts sample data for development

Expected tables:
- `users` - User accounts (id, email, username, password_hash)
- `expenses` - Expense records (id, user_id, amount, category, date, description)
- Categories likely include: Food, Travel, Bills, Health, Transport, Shopping, Entertainment

Database file: `expense_tracker.db` (gitignored)

## Route Structure

### Implemented Routes
- `GET /` - Landing page with hero, features, video modal, CTA
- `GET /register` - Registration form
- `GET /login` - Login form
- `GET /terms` - Terms and conditions
- `GET /privacy` - Privacy policy

### Placeholder Routes (To Be Implemented)
- `GET /logout` - Log out user
- `GET /profile` - User profile page
- `GET /expenses/add` - Add expense form
- `GET /expenses/<id>/edit` - Edit expense form
- `GET /expenses/<id>/delete` - Delete expense

Students will implement authentication, session management, and expense CRUD operations in future steps.

## Frontend Components

### Video Modal (landing.html)
- Button with ID `openVideoModal` triggers modal
- Modal structure: overlay + content + close button + iframe
- JavaScript in `main.js` handles:
  - Opening/closing modal
  - Stopping video playback on close (resets iframe src)
  - Closing via overlay click, close button, or Escape key
  - Body scroll prevention when open

### Mock Dashboard (landing.html)
Visual mockup showing:
- macOS-style window controls (red, yellow, green dots)
- Three stat cards: "This month", "Budget left", "Transactions"
- Horizontal bar chart with Food, Travel, Bills categories

## Testing

Testing framework is installed (`pytest`, `pytest-flask`) but no tests written yet.

When writing tests:
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

## Design System Notes

**Typography Scale:**
- Hero title: `clamp(2.75rem, 6vw, 4.5rem)`
- Section titles: `clamp(1.75rem, 3vw, 2.5rem)`
- Body: `1rem` (16px base)
- Small text: `0.8-0.9rem`

**Spacing:**
- Section padding: `5-6rem` vertical, `2rem` horizontal
- Card padding: `1.5-2rem`
- Gap between elements: `1-2rem`

**Border Radius:**
- `--radius-sm`: 6px (buttons, inputs)
- `--radius-md`: 12px (cards, modals)
- `--radius-lg`: 20px (large cards)

**Responsive Breakpoints:**
- `900px` - Switch to single-column layouts
- `600px` - Hide non-essential nav links, stack buttons

## Commits & Git Workflow

Use descriptive commit messages with area prefix:
```
landing: add privacy policy page and route
landing: redesign hero section to match mockup
auth: implement user registration
expenses: add expense creation form
```

## Currency

Application uses Indian Rupees (₹) as the currency symbol throughout.
