from app import db
from datetime import datetime

class Guest(db.Model):
    __tablename__ = "guests"

    id           = db.Column(db.Integer, primary_key=True)
    email        = db.Column(db.String(120), nullable=False)
    mac_address  = db.Column(db.String(17), nullable=False)
    ap_mac       = db.Column(db.String(17))
    ip_address   = db.Column(db.String(45))
    user_agent   = db.Column(db.String(255))
    session_minutes = db.Column(db.Integer, default=60)
    authorized_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Guest {self.email} - {self.mac_address}>" 