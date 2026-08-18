"""
Entry point for the Trekking Management Application.

Run with:  python run.py
On first run this will programmatically create instance/trekking.db and all
tables, then seed a single pre-existing Admin account (no admin registration
is allowed, per the assignment spec).

Default admin login:
    email:    admin@trekmanager.com
    password: Admin@123
(Change ADMIN_EMAIL / ADMIN_PASSWORD env vars to override.)
"""

import os
from app import create_app
from app.extensions import db
from app.models import User, ROLE_ADMIN, STATUS_ACTIVE

app = create_app()

ADMIN_NAME = os.environ.get("ADMIN_NAME", "System Admin")
ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@trekmanager.com")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "Admin@123")


def init_db():
    """Programmatically create all tables and seed the admin user."""
    instance_dir = os.path.join(os.path.dirname(__file__), "instance")
    os.makedirs(instance_dir, exist_ok=True)

    with app.app_context():
        db.create_all()

        if not User.query.filter_by(role=ROLE_ADMIN).first():
            admin = User(
                name=ADMIN_NAME,
                email=ADMIN_EMAIL,
                phone="0000000000",
                role=ROLE_ADMIN,
                status=STATUS_ACTIVE,
            )
            admin.set_password(ADMIN_PASSWORD)
            db.session.add(admin)
            db.session.commit()
            print(f"Seeded admin account -> email: {ADMIN_EMAIL}  password: {ADMIN_PASSWORD}")


if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="0.0.0.0", port=5000)
