// Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.query_reports["GST Report"] = {
	"filters": [

		{
			"fieldname":"branch",
			"label": ("Branch"),
			"fieldtype": "Link",
			"options": "Branch",
			"width": "100",
			"reqd": 1
		},
		{
			"fieldname":"from_date",
			"label": ("From Date"),
			"fieldtype": "Date",
			"width": "100",
			"reqd": 1
		},
		{
			"fieldname":"to_date",
			"label": ("To Date"),
			"fieldtype": "Date",
			"width": "100",
			"reqd": 1
		},
		{
			"fieldname":"account_head",
			"label": ("Account Head"),
			"fieldtype": "Link",
			"options": "Account",
			"width": "100",
			"reqd": 1
		},

	]
};
