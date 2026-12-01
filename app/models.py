from datetime import datetime, timezone
from app import db

WEBSITE_STATUS_CHOICES = ("none", "broken", "expired", "working")


class Lead(db.Model):
    """A prospective local business lead for web development outreach."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    business_type = db.Column(db.String(80))
    area = db.Column(db.String(120))
    phone = db.Column(db.String(40))
    email = db.Column(db.String(120))
    website_status = db.Column(db.String(20))
    demo_url = db.Column(db.String(255))
    notes = db.Column(db.Text)
    status = db.Column(db.String(30), nullable=False, default="new")
    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self) -> str:
        return f"<Lead {self.id}: {self.name}>"
