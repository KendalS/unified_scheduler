

def sync_rental_on_complete(doc, method=None):
    if doc.status == "Completed" and getattr(doc, "rental_reservation", None) and "DELIVERY" in (doc.subject or "").upper():
        if frappe.db.exists("Rental Reservation", doc.rental_reservation):
            st = frappe.db.get_value("Rental Reservation", doc.rental_reservation, "status")
            if st in ("Draft", "Confirmed", "Pre-Staged"):
                frappe.db.set_value("Rental Reservation", doc.rental_reservation, "status", "On Rent")
