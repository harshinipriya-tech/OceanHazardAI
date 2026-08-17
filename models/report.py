from datetime import datetime
from database.database import db


class HazardReport(db.Model):
    __tablename__ = "hazard_reports"

    id = db.Column(db.Integer, primary_key=True)

    description = db.Column(db.Text, nullable=False)

    image_filename = db.Column(db.String(255), nullable=True)

    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)

    severity = db.Column(db.String(50), nullable=True)
    confidence = db.Column(db.Float, nullable=True)

    ai_explanation = db.Column(db.Text, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )