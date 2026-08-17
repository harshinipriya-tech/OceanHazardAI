from flask import Flask, render_template, request
from database.database import db
from models.report import HazardReport

app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ocean_hazard.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()
@app.route("/")
def home():
    return render_template("report_hazard.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")




@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":

        description = request.form.get("description")
        latitude = request.form.get("latitude")
        longitude = request.form.get("longitude")

        # Basic AI-style hazard classification
        text = description.lower() if description else ""

        if any(
            word in text
            for word in [
                "oil spill",
                "chemical",
                "toxic",
                "fuel"
            ]
        ):
            severity = "High"
            confidence = 0.90
            ai_explanation = (
                "The report contains keywords indicating "
                "a potentially serious environmental hazard."
            )

        elif any(
            word in text
            for word in [
                "dead fish",
                "pollution",
                "waste",
                "garbage",
                "plastic"
            ]
        ):
            severity = "Medium"
            confidence = 0.80
            ai_explanation = (
                "The report indicates possible marine "
                "or coastal pollution."
            )

        else:
            severity = "Low"
            confidence = 0.65
            ai_explanation = (
                "The reported hazard does not match "
                "a high-risk hazard category."
            )

        # Create report
        report = HazardReport(
            description=description,
            latitude=float(latitude) if latitude else None,
            longitude=float(longitude) if longitude else None,
            severity=severity,
            confidence=confidence,
            ai_explanation=ai_explanation
        )

        # Save report
        db.session.add(report)
        db.session.commit()

        return "Hazard report saved successfully!"

    return render_template("report_hazard.html")

@app.route("/map")
def hazard_map():
    reports = HazardReport.query.all()

    reports_data = [
        {
            "id": report.id,
            "description": report.description,
            "latitude": report.latitude,
            "longitude": report.longitude,
            "severity": report.severity
        }
        for report in reports
    ]

    return render_template(
        "map.html",
        reports=reports_data
    )
@app.route("/analytics")
def analytics():

    # Get all reports
    reports = HazardReport.query.all()

    # Count severity levels
    high = sum(
        1 for r in reports
        if r.severity == "High"
    )

    medium = sum(
        1 for r in reports
        if r.severity == "Medium"
    )

    low = sum(
        1 for r in reports
        if r.severity == "Low"
    )

    unclassified = sum(
        1 for r in reports
        if not r.severity
    )

    return render_template(
        "analytics.html",
        total=len(reports),
        high=high,
        medium=medium,
        low=low,
        unclassified=unclassified
    )


if __name__ == "__main__":
    app.run(debug=True)