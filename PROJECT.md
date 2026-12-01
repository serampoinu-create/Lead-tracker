# Lead Tracker

A small web app for tracking freelance web development outreach to local businesses in Imphal, such as cafes and clinics. It records leads, the demo sites sent to them, message history, and follow-up reminders.

## Goal
Replace manual tracking in notes and chat apps with one place to see every lead, its status, and what needs a follow-up today.

## Stack
- Python 3, Flask
- SQLite with SQLAlchemy
- Jinja2 templates with Tailwind CSS (via CDN)
- python-dotenv for configuration
- pytest for tests

## Scope (version 1)
- Add, edit, and delete leads (name, business type, area, phone, email, website status, demo URL, notes)
- Lead statuses: new, demo sent, follow-up due, interested, declined, won
- Message log per lead (date, channel, text)
- Dashboard showing leads due for follow-up (no reply after 3 days)
- Filter leads by status and business type
- CSV import of leads

## Out of scope (for now)
- Automatic demo generation
- Google Places lead search
- Sending WhatsApp or email messages automatically
- Authentication

## Stages
1. [x] Project setup: Flask app, config, SQLite database, base template
2. [x] Lead model and CRUD routes
3. [ ] Status field and lead list with filters
4. [ ] Message log per lead
5. [ ] Follow-up dashboard (3-day rule)
6. [ ] CSV import
7. [ ] Tests for status and follow-up logic
8. [ ] Deploy to Render

## Working notes
- Read this file at the start of each session and update the checkboxes at the end.
- Keep each change small and commit after each working stage.
- Never commit API keys or the `.env` file.