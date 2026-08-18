# Trekking Management Application

A Flask + Jinja2 + Bootstrap + SQLite web application for managing trek approvals,
bookings, staff assignment, and trekking history across three roles: **Admin**,
**Trek Staff**, and **User (Trekker)**.

## Tech Stack
- **Backend:** Flask (application factory + blueprints)
- **Frontend:** Jinja2 templates, Bootstrap 5, custom CSS (no JS used for core logic)
- **Database:** SQLite, created programmatically via SQLAlchemy models (no manual DB Browser use)
- **Auth:** Flask-Login, Werkzeug password hashing

## Project Structure
```
trekking_app/
├── run.py                  # Entry point — creates DB tables & seeds admin, then runs server
├── config.py                # App configuration (DB URI, secret key)
├── requirements.txt
├── instance/                 # SQLite DB lives here (created automatically)
└── app/
    ├── __init__.py            # App factory, blueprint registration
    ├── extensions.py          # db, login_manager singletons
    ├── models.py               # User, Trek, Booking models
    ├── decorators.py           # role_required, approved_required
    ├── routes/
    │   ├── main.py              # Landing page
    │   ├── auth.py               # Register / Login / Logout
    │   ├── admin.py               # Admin functionality
    │   ├── staff.py                # Trek staff functionality
    │   └── user.py                 # Trekker functionality
    ├── templates/                    # Jinja2 templates (base, auth, admin, staff, user)
    └── static/css/style.css            # Custom theme
```

## Setup & Run

```bash
# 1. Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app (creates instance/trekking.db and seeds the admin account
#    automatically on first run)
python run.py
```

The app will be available at **http://127.0.0.1:5000**.

### Default Admin Login
```
Email:    admin@trekmanager.com
Password: Admin@123
```
(Override with `ADMIN_EMAIL` / `ADMIN_PASSWORD` / `ADMIN_NAME` environment
variables before first run if you want a different admin account.)

To reset the database, simply delete `instance/trekking.db` and re-run `python run.py`.

## Role Walkthrough

### Admin (pre-seeded, no registration)
1. Log in with the default admin credentials above.
2. **Treks** → Add New Trek → fill in name/location/difficulty/duration/slots/dates.
3. **Staff** → approve pending staff registrations (or blacklist them).
4. Back in **Treks**, click **Assign** on a trek and pick an approved staff member
   (this also moves the trek from `Pending` to `Approved`).
5. **Users** → view/blacklist trekkers. **Bookings** → view every booking in the system.
6. **Search** → look up treks, staff, or users by name or ID.

### Trek Staff
1. Register at `/auth/register` choosing role **Trek Staff** — account starts `Pending`.
2. Wait for admin approval (login is blocked until approved).
3. Once approved and assigned a trek by the admin, log in → **My Dashboard** shows
   assigned treks and registered-trekker counts.
4. Open a trek to: set it **Open** for booking, update available slots / status,
   view the participant list, or mark it **Completed**.

### User (Trekker)
1. Register at `/auth/register` choosing role **Trekker (User)** — active immediately.
2. **Browse Treks** — filter by location/difficulty/keyword, book any `Open` trek
   with available slots (booking is blocked once slots hit 0, or if you've already
   booked that trek).
3. **My Bookings** — view booking history and cancel active bookings (returns the slot).
4. **Profile** — update name/phone/password.

## Core Business Rules Implemented
- Only a pre-seeded Admin exists — there is no admin self-registration route.
- Trek Staff cannot access their dashboard until approved by Admin.
- Booking is only allowed when a trek's status is `Open` **and** `available_slots > 0`;
  slots decrement/increment atomically on booking/cancellation, preventing overbooking.
- Only the staff member assigned to a trek can update or manage it (enforced server-side,
  returns 403 otherwise).
- Blacklisted users/staff are blocked at login regardless of password correctness.
- Phone numbers must be unique across all accounts (enforced both at the form level and
  via a database `unique` constraint), and are required at registration.
- Full booking history is retained (status moves to `Cancelled`/`Completed` rather than
  being deleted) so Admin can view historical data.
- Trek start/end dates cannot be set in the past, and the end date cannot precede the
  start date (checked on both creation and edit).

