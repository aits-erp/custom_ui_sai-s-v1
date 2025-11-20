frappe.query_reports["Most Selling Item - Report"] = {
    filters: [
        {
            fieldname: "limit",
            label: __("Limit"),
            fieldtype: "Select",
            default: 50,
			options: "\n100\n50"
        },
        {
            fieldname: "item_group",
            label: __("Item Group"),
            fieldtype: "Link",
            options: "Item Group"
        },
        {
            fieldname: "sort_by",
            label: __("Sort By"),
            fieldtype: "Select",
            options: "\nQuantity\nAmount",
            default: "Quantity"
        }
    ]
};
