from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Guest
from app.unifi import authorize_guest

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    mac = request.args.get("id", "")
    ap  = request.args.get("ap", "")

    return render_template("login.html", mac=mac, ap=ap)


@bp.route("/authenticate", methods=["POST"])
def authenticate():
    email = request.form.get("email")
    mac   = request.form.get("mac")
    ap    = request.form.get("ap")

    if not email or not mac:
        flash("Email and MAC address are required.")
        return redirect(url_for("main.index"))

    minutes = 60

    guest = Guest(
        email=email,
        mac_address=mac,
        ap_mac=ap,
        ip_address=request.remote_addr,
        user_agent=request.headers.get("User-Agent"),
        session_minutes=minutes,
    )
    db.session.add(guest)
    db.session.commit()

    success = authorize_guest(mac, minutes=minutes)

    if not success:
        flash("Authorization failed. Please try again.")
        return redirect(url_for("main.index"))

    return redirect(url_for("main.success"))


@bp.route("/success")
def success():
    return render_template("success.html")

@bp.route("/admin")
def admin():
    guests = Guest.query.all()
    return render_template("admin.html", guests=guests)    