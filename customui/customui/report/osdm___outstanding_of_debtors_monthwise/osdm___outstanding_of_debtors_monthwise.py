import frappe

def execute(filters=None):
    filters = filters or {}

    month = filters.get("month")
    year = filters.get("year")

    # Map month to number
    month_map = {
        "January": 1, "February": 2, "March": 3, "April": 4,
        "May": 5, "June": 6, "July": 7, "August": 8,
        "September": 9, "October": 10, "November": 11, "December": 12
    }

    month_no = month_map.get(month)

    # Date Range
    from_date = f"{year}-{month_no:02d}-01"
    to_date = frappe.utils.get_last_day(from_date)

    return get_columns(), get_data(from_date, to_date, filters)


def get_columns():
    return [
        {"label": "Debtor", "fieldname": "customer", "fieldtype": "Link", "options": "Customer", "width": 200},
        {
            "label": "Outstanding",
            "fieldname": "outstanding",
            "fieldtype": "Currency",
            "width": 150
        },
        {
            "label": "View Invoices",
            "fieldname": "link",
            "fieldtype": "Data",
            "width": 160
        }
    ]


def get_data(from_date, to_date, filters):

    query = """
        SELECT
            si.customer AS customer,
            SUM(si.outstanding_amount) AS outstanding
        FROM `tabSales Invoice` si
        WHERE si.docstatus = 1
        AND si.posting_date BETWEEN %(from_date)s AND %(to_date)s
        GROUP BY si.customer
    """

    data = frappe.db.sql(query, {"from_date": from_date, "to_date": to_date}, as_dict=True)

    # Add hyperlink column
    for d in data:
        d["link"] = f"<a href='/app/sales-invoice?customer={d.customer}' target='_blank'>View</a>"

    return data