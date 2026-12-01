from flask import Blueprint, flash, redirect, render_template, request, url_for
from app import db
from app.models import Lead, WEBSITE_STATUS_CHOICES

main_bp = Blueprint("main", __name__)


def _extract_lead_form(form) -> dict[str, str]:
    """Read and strip Lead fields from submitted form data."""
    return {
        "name": form.get("name", "").strip(),
        "business_type": form.get("business_type", "").strip(),
        "area": form.get("area", "").strip(),
        "phone": form.get("phone", "").strip(),
        "email": form.get("email", "").strip(),
        "website_status": form.get("website_status", "").strip(),
        "demo_url": form.get("demo_url", "").strip(),
        "notes": form.get("notes", "").strip(),
    }


def _validate_lead_form(data: dict[str, str]) -> str | None:
    """Return an error message if the submitted Lead data is invalid."""
    if not data["name"]:
        return "Name is required."
    if data["website_status"] and data["website_status"] not in WEBSITE_STATUS_CHOICES:
        return "Invalid website status."
    return None


def _apply_lead_data(lead: Lead, data: dict[str, str]) -> None:
    """Assign validated form fields onto a Lead instance."""
    lead.name = data["name"]
    lead.business_type = data["business_type"] or None
    lead.area = data["area"] or None
    lead.phone = data["phone"] or None
    lead.email = data["email"] or None
    lead.website_status = data["website_status"] or None
    lead.demo_url = data["demo_url"] or None
    lead.notes = data["notes"] or None


@main_bp.route("/")
def index():
    """Render the home page."""
    return render_template("index.html")


@main_bp.route("/leads")
def list_leads():
    """Render the list of all leads."""
    leads = Lead.query.order_by(Lead.created_at.desc(), Lead.id.desc()).all()
    return render_template("leads/list.html", leads=leads)


@main_bp.route("/leads/new", methods=["GET", "POST"])
def create_lead():
    """Show the new lead form or save a new lead."""
    if request.method == "POST":
        data = _extract_lead_form(request.form)
        error = _validate_lead_form(data)
        if error:
            flash(error, "error")
            return (
                render_template(
                    "leads/form.html",
                    lead=None,
                    form_data=data,
                    website_statuses=WEBSITE_STATUS_CHOICES,
                ),
                400,
            )

        lead = Lead()
        _apply_lead_data(lead, data)
        db.session.add(lead)
        db.session.commit()
        flash("Lead saved.", "success")
        return redirect(url_for("main.lead_detail", lead_id=lead.id))

    return render_template(
        "leads/form.html",
        lead=None,
        form_data={},
        website_statuses=WEBSITE_STATUS_CHOICES,
    )


@main_bp.route("/leads/<int:lead_id>")
def lead_detail(lead_id: int):
    """Render the detail page for a single lead."""
    lead = db.get_or_404(Lead, lead_id)
    return render_template("leads/detail.html", lead=lead)


@main_bp.route("/leads/<int:lead_id>/edit", methods=["GET", "POST"])
def edit_lead(lead_id: int):
    """Show the edit form or update an existing lead."""
    lead = db.get_or_404(Lead, lead_id)

    if request.method == "POST":
        data = _extract_lead_form(request.form)
        error = _validate_lead_form(data)
        if error:
            flash(error, "error")
            return (
                render_template(
                    "leads/form.html",
                    lead=lead,
                    form_data=data,
                    website_statuses=WEBSITE_STATUS_CHOICES,
                ),
                400,
            )

        _apply_lead_data(lead, data)
        db.session.commit()
        flash("Lead saved.", "success")
        return redirect(url_for("main.lead_detail", lead_id=lead.id))

    return render_template(
        "leads/form.html",
        lead=lead,
        form_data={},
        website_statuses=WEBSITE_STATUS_CHOICES,
    )


@main_bp.route("/leads/<int:lead_id>/delete", methods=["POST"])
def delete_lead(lead_id: int):
    """Delete a lead and redirect to the leads list."""
    lead = db.get_or_404(Lead, lead_id)
    db.session.delete(lead)
    db.session.commit()
    flash("Lead deleted.", "success")
    return redirect(url_for("main.list_leads"))
