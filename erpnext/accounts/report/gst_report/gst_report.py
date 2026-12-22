# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import getdate


def execute(filters=None):
	filters = frappe._dict(filters or {})
	validate_filters(filters)
	data = get_data(filters)
	return get_columns(), data, None, None


def validate_filters(filters):
	for field in ("from_date", "to_date", "account_head"):
		if not filters.get(field):
			frappe.throw(_("{0} is required").format(_(frappe.unscrub(field))))

	if getdate(filters.from_date) > getdate(filters.to_date):
		frappe.throw(_("From Date cannot be after To Date"))


def get_columns():
	return [
		{"fieldname": "posting_date", "label": _("Date"), "fieldtype": "Date", "width": 110},
		{"fieldname": "voucher_type", "label": _("Voucher Type"), "fieldtype": "Data", "hidden": 1},
		{"fieldname": "account_head", "label": _("Account"), "fieldtype": "Link", "options": "Account", "width": 220},
		{"fieldname": "taxable_amount", "label": _("Taxable Amount"), "fieldtype": "Currency", "options": "currency", "width": 150},
		{"fieldname": "gst_amount", "label": _("GST Amount"), "fieldtype": "Currency", "options": "currency", "width": 140},
		{"fieldname": "tax_invoice_no", "label": _("Tax Invoice No"), "fieldtype": "Dynamic Link", "options": "voucher_type", "width": 180},
		{"fieldname": "against", "label": _("Against"), "fieldtype": "Dynamic Link", "options": "party_type", "width": 200},
		{"fieldname": "party_type", "label": _("Party Type"), "fieldtype": "Data", "hidden": 1},
		{"fieldname": "currency", "label": _("Currency"), "fieldtype": "Link", "options": "Currency", "hidden": 1},
	]


def get_data(filters):
	filters.accounts = get_accounts(filters.account_head)
	filters.branch = filters.get("branch") or ""

	return frappe.db.sql(
		"""
		SELECT
			si.posting_date,
			'Outward' AS supply_type,
			'Sales Invoice' AS voucher_type,
			stc.account_head,
			si.total AS taxable_amount,
			SUM(stc.tax_amount) AS gst_amount,
			SUM(stc.base_tax_amount) AS base_gst_amount,
			si.name AS tax_invoice_no,
			si.customer AS against,
			'Customer' AS party_type,
			si.currency
		FROM `tabSales Invoice` si
		INNER JOIN `tabSales Taxes and Charges` stc
			ON stc.parent = si.name
			AND stc.parenttype = 'Sales Invoice'
		WHERE
			si.docstatus = 1
			AND (%(branch)s = '' OR si.branch = %(branch)s)
			AND si.posting_date BETWEEN %(from_date)s AND %(to_date)s
			AND stc.account_head IN %(accounts)s
		GROUP BY si.name, stc.account_head

		UNION ALL

		SELECT
			pi.posting_date,
			'Inward' AS supply_type,
			'Purchase Invoice' AS voucher_type,
			ptc.account_head,
			pi.total AS taxable_amount,
			SUM(IF(ptc.add_deduct_tax = 'Deduct', -ptc.tax_amount, ptc.tax_amount)) AS gst_amount,
			SUM(IF(ptc.add_deduct_tax = 'Deduct', -ptc.base_tax_amount, ptc.base_tax_amount)) AS base_gst_amount,
			pi.name AS tax_invoice_no,
			pi.supplier AS against,
			'Supplier' AS party_type,
			pi.currency
		FROM `tabPurchase Invoice` pi
		INNER JOIN `tabPurchase Taxes and Charges` ptc
			ON ptc.parent = pi.name
			AND ptc.parenttype = 'Purchase Invoice'
		WHERE
			pi.docstatus = 1
			AND (%(branch)s = '' OR pi.branch = %(branch)s)
			AND pi.posting_date BETWEEN %(from_date)s AND %(to_date)s
			AND ptc.account_head IN %(accounts)s
		GROUP BY pi.name, ptc.account_head

		ORDER BY supply_type DESC, posting_date, tax_invoice_no, account_head
		""",
		filters,
		as_dict=True,
	)


def get_accounts(account):
	"""Return the selected account, plus all accounts under it if it is a group."""
	lft, rgt = frappe.db.get_value("Account", account, ["lft", "rgt"])
	return frappe.get_all(
		"Account",
		filters={"lft": [">=", lft], "rgt": ["<=", rgt]},
		pluck="name",
	)