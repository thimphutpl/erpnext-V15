// Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

// frappe.query_reports["Cash Book"] = {
// 	"filters": [
// 		{
//             "fieldname": "fiscal_year",
//             "label": "Fiscal Year",
//             "fieldtype": "Link",
//             "options": "Fiscal Year",
//             "reqd": 0
//         },
//         {
//             "fieldname": "company",
//             "label": "Company",
//             "fieldtype": "Link",
//             "options": "Company",
//             "reqd": 0
//         },
//         {
//             "fieldname": "account",
//             "label": "Account",
//             "fieldtype": "Link",
//             "options": "Account",
//             "reqd": 0
//         },
// 	]
// }


// Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.query_reports["Cash Book"] = {
    filters: [
        {
            fieldname: "company",
            label: __("Company"),
            fieldtype: "Link",
            options: "Company",
            reqd: 1,
            default: frappe.defaults.get_user_default("Company"),
        },
         {
            fieldname: "fiscal_year",
            label: __("Fiscal Year"),
            fieldtype: "Link",
            options:"Fiscal Year",
             reqd: 1,
        },
        {
            fieldname: "from_date",
            label: __("From Date"),
            fieldtype: "Date",
            reqd: 1,
            default: frappe.datetime.add_months(frappe.datetime.get_today(), -1),
        },
        {
            fieldname: "to_date",
            label: __("To Date"),
            fieldtype: "Date",
            reqd: 1,
            default: frappe.datetime.get_today(),
        },
        {
            fieldname: "account",
            label: __("Cash / Bank Account"),
            fieldtype: "Link",
            options: "Account",
            get_query: function () {
                return {
                    filters: {
                        account_type: ["in", ["Cash", "Bank"]],
                        is_group: 0,
                    },
                };
            },
        },
        {
            fieldname: "cost_center",
            label: __("Cost Center"),
            fieldtype: "Link",
            options: "Cost Center",
        },
    ],

    onload: function (report) {
        report.page.add_inner_button(__("Clear Filters"), function () {
            report.set_filter_value("company", frappe.defaults.get_user_default("Company"));
            report.set_filter_value("from_date", frappe.datetime.add_months(frappe.datetime.get_today(), -1));
            report.set_filter_value("to_date", frappe.datetime.get_today());
            report.set_filter_value("account", null);
            report.set_filter_value("cost_center", null);
        });
    },
};
