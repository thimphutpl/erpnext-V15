# # # # Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
# # # # For license information, please see license.txt

# # # import frappe

# # # def execute(filters=None):
# # # 	if not filters:
# # # 		filters = {}
# # # 	columns = [
# # # 		{"label": "Date", "fieldname": "posting_date", "fieldtype": "Date", "width": 100},
# # # 		{"label": "Journal Entry", "fieldname": "name", "fieldtype": "Link", "options": "Journal Entry", "width": 150},
# # # 		{"label": "Account", "fieldname": "account", "fieldtype": "Link", "options": "Account", "width": 150},
# # # 		{"label": "Receipt Cash Amount", "fieldname": "cash_amount", "fieldtype": "Currency", "width": 200},
# # # 		{"label": "Receipt Bank Amount", "fieldname": "bank_amount", "fieldtype": "Currency", "width": 200},
# # # 		{"label": "Total Amount", "fieldname": "total_amount", "fieldtype": "Currency", "width": 200},
# # # 		{"label": "Payment Cash Amount", "fieldname": "payment_cash_amount", "fieldtype": "Currency", "width": 200},
# # # 		{"label": "Payment Bank Amount", "fieldname": "payment_bank_amount", "fieldtype": "Currency", "width": 200},
# # # 		{"label": "Total Amount", "fieldname": "payment_total_amount", "fieldtype": "Currency", "width": 200},
# # # 		{"label": "Cheque Number", "fieldname": "cheque_no", "fieldtype": "Data", "width": 200},
# # # 		{"label": "Cost Center", "fieldname": "cost_center", "fieldtype": "Link", "options": "Cost Center", "width": 150},
# # # 		{"label": "Company", "fieldname": "company", "fieldtype": "Link", "options": "Company", "width": 150},
# # # 		{"label": "Fiscal Year", "fieldname": "fiscal_year", "fieldtype": "Link", "options": "Fiscal Year", "width": 150},
# # # 	]
# # # 	conditions = []
# # # 	values = []

# # # 	if filters.get("company"):
# # # 		conditions.append("je.company = %s")
# # # 		values.append(filters.get("company"))

# # # 	if filters.get("fiscal_year"):
# # # 		conditions.append("je.fiscal_year = %s")
# # # 		values.append(filters.get("fiscal_year"))

# # # 	if filters.get("account"):
# # # 		conditions.append("je.account = %s")
# # # 		values.append(filters.get("account"))	

# # # 	# Add condition to filter only Cash and Bank accounts
# # # 	conditions.append("(acc.parent_account LIKE '12 a - Cash - RBA%%' OR acc.parent_account LIKE '12 b - Bank - RBA%%')")
	
# # # 	where_clause = " AND ".join(conditions)
	
# # # 	query = """
# # # 		SELECT
# # # 			j.posting_date,
# # # 			j.name,
# # # 			j.cheque_no,
# # # 			je.company,
# # # 			je.fiscal_year,
# # # 			je.cost_center,
# # # 			je.account,
# # # 			SUM(CASE 
# # # 				WHEN acc.parent_account LIKE '12 a - Cash - RBA%%' 
# # # 				THEN IFNULL(je.debit_in_account_currency, 0)
# # # 				ELSE 0 
# # # 			END) as cash_amount,
# # # 			SUM(CASE 
# # # 				WHEN acc.parent_account LIKE '12 b - Bank - RBA%%' 
# # # 				THEN IFNULL(je.debit_in_account_currency, 0)
# # # 				ELSE 0 
# # # 			END) as bank_amount,
# # # 			SUM(CASE 
# # # 				WHEN acc.parent_account LIKE '12 a - Cash - RBA%%' 
# # # 				THEN IFNULL(je.credit_in_account_currency, 0)
# # # 				ELSE 0 
# # # 			END) as payment_cash_amount,
# # # 			SUM(CASE 
# # # 				WHEN acc.parent_account LIKE '12 b - Bank - RBA%%' 
# # # 				THEN IFNULL(je.credit_in_account_currency, 0)
# # # 				ELSE 0 
# # # 			END) as payment_bank_amount
# # # 		FROM
# # # 			`tabGL Entry` je
# # # 		LEFT JOIN
# # # 			`tabAccount` acc
# # # 				ON acc.name = je.account
# # # 		LEFT JOIN
# # # 			`tabJournal Entry` j
# # # 				ON j.name = je.voucher_no		
# # # 	"""
	
# # # 	if where_clause:
# # # 		query += f" WHERE {where_clause}"
	
# # # 	query += """
# # # 		GROUP BY
# # # 			je.company,
# # # 			je.fiscal_year,
# # # 			je.cost_center,
# # # 			je.account,
# # # 			j.name
# # # 	"""
	
# # # 	if values:
# # # 		data = frappe.db.sql(query, tuple(values), as_dict=True)
# # # 	else:
# # # 		data = frappe.db.sql(query, as_dict=True)
	
# # # 	for idx, row in enumerate(data, start=1):
# # # 		row["idx"] = idx
		
# # # 		cash_amt = row.get("cash_amount") or 0
# # # 		bank_amt = row.get("bank_amount") or 0

# # # 		p_cash_amt = row.get("payment_cash_amount") or 0
# # # 		p_bank_amt = row.get("payment_bank_amount") or 0
		
# # # 		# Calculate total
# # # 		row["total_amount"] = cash_amt + bank_amt
# # # 		row["payment_total_amount"] = p_cash_amt + p_bank_amt

# # # 	return columns, data


# # # Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
# # # For license information, please see license.txt

# # import frappe
# # from frappe import _
# # from frappe.utils import flt, getdate


# # def execute(filters=None):
# #     if not filters:
# #         filters = {}

# #     validate_filters(filters)
# #     columns = get_columns()
# #     data = get_data(filters)
    
# #     # Return 1 at the end to suppress Frappe's default total row
# #     return columns, data, None, None, None, 1


# # def validate_filters(filters):
# #     if not filters.get("company"):
# #         frappe.throw(_("Company is required"))
# #     if not filters.get("from_date") or not filters.get("to_date"):
# #         frappe.throw(_("From Date and To Date are required"))


# # def get_columns():
# #     # Added specific columns for Cash and Bank as per the image
# #     return [
# #         {"label": "Date", "fieldname": "posting_date", "fieldtype": "Date", "width": 90},
# #         {"label": "V.No.", "fieldname": "voucher_no", "fieldtype": "Dynamic Link", "options": "voucher_type", "width": 120},
        
# #         # Receipts (Debit)
# #         {"label": "Receipts Cash", "fieldname": "receipt_cash", "fieldtype": "Currency", "width": 120},
# #         {"label": "Receipts Bank", "fieldname": "receipt_bank", "fieldtype": "Currency", "width": 120},
# #          {"label": "Receipts Amount", "fieldname": "receipt_amount", "fieldtype": "Currency", "width": 120},
        
# #         # Payments (Credit)
# #         {"label": "Payments Cash", "fieldname": "payment_cash", "fieldtype": "Currency", "width": 120},
# #         {"label": "Payments Bank", "fieldname": "payment_bank", "fieldtype": "Currency", "width": 120},
# #          {"label": "Payments Amount", "fieldname": "payment_amount", "fieldtype": "Currency", "width": 120},
        
# #         {"label": "Particulars", "fieldname": "particulars", "fieldtype": "Data", "width": 300},
        
# #         # Running Balances
# #         {"label": "Balance Cash", "fieldname": "balance_cash", "fieldtype": "Currency", "width": 120},
# #         {"label": "Balance Bank", "fieldname": "balance_bank", "fieldtype": "Currency", "width": 120},
# #     ]


# # def get_data(filters):
# #     company = filters["company"]
# #     from_date = getdate(filters["from_date"])
# #     to_date = getdate(filters["to_date"])

# #     # 1. Get Opening Balances (Combined or Split)
# #     opening_cash, opening_bank = get_opening_balances(company, from_date)
    
# #     rows = []
    
# #     # Add Opening Balance Row
# #     rows.append({
# #         "posting_date": None,
# #         "voucher_no": "",
# #         "particulars": "<b>Opening Balance B/F</b>",
# #         "receipt_amount": None,
# #         "receipt_cash": None,
# #         "receipt_bank": None,
# #         "payment_amount": None,
# #         "payment_cash": None,
# #         "payment_bank": None,
# #         # "balance_cash": flt(opening_cash, 2),
# #         # "balance_bank": flt(opening_bank, 2),
# #     })

# #     # 2. Get Transactions grouped by Voucher
# #     # We group by voucher_no so one row represents one complete Journal/Payment entry
# #     transactions = frappe.db.sql("""
# #         SELECT 
# #             gle.voucher_type,
# #             gle.voucher_no,
# #             MIN(gle.posting_date) AS posting_date,
# #             SUM(CASE WHEN acc.account_type = 'Cash' THEN gle.debit_in_account_currency ELSE 0 END) AS rec_cash,
# #             SUM(CASE WHEN acc.account_type = 'Bank' THEN gle.debit_in_account_currency ELSE 0 END) AS rec_bank,
# #             SUM(CASE WHEN acc.account_type = 'Cash' THEN gle.credit_in_account_currency ELSE 0 END) AS pay_cash,
# #             SUM(CASE WHEN acc.account_type = 'Bank' THEN gle.credit_in_account_currency ELSE 0 END) AS pay_bank,
# #             GROUP_CONCAT(DISTINCT gle.against) AS against_account,
# #             GROUP_CONCAT(DISTINCT gle.remarks) AS remarks
# #         FROM `tabGL Entry` gle
# #         INNER JOIN `tabAccount` acc ON acc.name = gle.account
# #         WHERE gle.company = %(company)s
# #           AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s
# #           AND gle.is_cancelled = 0
# #           AND acc.account_type IN ('Cash', 'Bank')
# #         GROUP BY gle.voucher_type, gle.voucher_no
# #         ORDER BY posting_date, gle.voucher_no
# #     """, {
# #         "company": company,
# #         "from_date": from_date,
# #         "to_date": to_date
# #     }, as_dict=True)

# #     running_cash = flt(opening_cash)
# #     running_bank = flt(opening_bank)

# #     for t in transactions:
# #         r_cash = flt(t.rec_cash)
# #         r_bank = flt(t.rec_bank)
# #         p_cash = flt(t.pay_cash)
# #         p_bank = flt(t.pay_bank)

# #         # Update running balances
# #         running_cash += (r_cash - p_cash)
# #         running_bank += (r_bank - p_bank)
        
# #         # Calculate column totals
# #         rec_amt = r_cash + r_bank
# #         pay_amt = p_cash + p_bank

# #         # Format Particulars (e.g., "To Acc - Remarks" or "By Acc - Remarks")
# #         particulars = format_particulars(t.against_account, t.remarks, rec_amt > 0)

# #         rows.append({
# #             "posting_date": t.posting_date,
# #             "voucher_type": t.voucher_type,
# #             "voucher_no": t.voucher_no,
# #             "particulars": particulars,
# #             "receipt_amount": rec_amt if rec_amt else None,
# #             "receipt_cash": r_cash if r_cash else None,
# #             "receipt_bank": r_bank if r_bank else None,
# #             "payment_amount": pay_amt if pay_amt else None,
# #             "payment_cash": p_cash if p_cash else None,
# #             "payment_bank": p_bank if p_bank else None,
# #             "balance_cash": flt(running_cash, 2),
# #             "balance_bank": flt(running_bank, 2),
# #         })

# #     # Add Closing Balance Row
# #     rows.append({
# #         "posting_date": None,
# #         "voucher_no": "",
# #         "particulars": "<b>Closing Balance C/F</b>",
# #         "receipt_amount": None,
# #         "receipt_cash": None,
# #         "receipt_bank": None,
# #         "payment_amount": None,
# #         "payment_cash": None,
# #         "payment_bank": None,
# #         # "balance_cash": flt(running_cash, 2),
# #         # "balance_bank": flt(running_bank, 2),
# #     })

# #     return rows


# # def get_opening_balances(company, from_date):
# #     res = frappe.db.sql("""
# #         SELECT 
# #             SUM(CASE WHEN acc.account_type = 'Cash' THEN gle.debit_in_account_currency ELSE 0 END) AS cash_dr,
# #             SUM(CASE WHEN acc.account_type = 'Cash' THEN gle.credit_in_account_currency ELSE 0 END) AS cash_cr,
# #             SUM(CASE WHEN acc.account_type = 'Bank' THEN gle.debit_in_account_currency ELSE 0 END) AS bank_dr,
# #             SUM(CASE WHEN acc.account_type = 'Bank' THEN gle.credit_in_account_currency ELSE 0 END) AS bank_cr
# #         FROM `tabGL Entry` gle
# #         INNER JOIN `tabAccount` acc ON acc.name = gle.account
# #         WHERE gle.company = %(company)s
# #           AND gle.posting_date < %(from_date)s
# #           AND gle.is_cancelled = 0
# #           AND acc.account_type IN ('Cash', 'Bank')
# #     """, {"company": company, "from_date": from_date}, as_dict=True)
    
# #     if res and res[0].cash_dr is not None:
# #         o_cash = flt(res[0].cash_dr) - flt(res[0].cash_cr)
# #         o_bank = flt(res[0].bank_dr) - flt(res[0].bank_cr)
# #         return o_cash, o_bank
# #     return 0.0, 0.0


# # def format_particulars(against, remarks, is_receipt):
# #     prefix = "To " if is_receipt else "By "
# #     parts = []
# #     if against:
# #         parts.append(against)
# #     if remarks and remarks != against:
# #         parts.append(remarks)
    
# #     if parts:
# #         return prefix + " - ".join(parts)
# #     return prefix + "Misc."


# # import frappe
# # from frappe import _
# # from frappe.utils import flt, getdate


# # def execute(filters=None):
# #     if not filters:
# #         filters = {}

# #     validate_filters(filters)
# #     columns = get_columns()
# #     data = get_data(filters)
    
# #     # Return 1 at the end to suppress Frappe's default total row
# #     return columns, data, None, None, None, 1


# # def validate_filters(filters):
# #     if not filters.get("company"):
# #         frappe.throw(_("Company is required"))
# #     if not filters.get("from_date") or not filters.get("to_date"):
# #         frappe.throw(_("From Date and To Date are required"))

# # def get_columns():
# #     return [
# #         # DR. (Receipts)
# #         {
# #             "label": "Date",
# #             "fieldname": "posting_date",
# #             "fieldtype": "Date",
# #             "width": 90
# #         },
# #         {
# #             "label": "V.No.",
# #             "fieldname": "receipts_voucher_no",
# #             "fieldtype": "Dynamic Link",
# #             "options": "receipts_voucher_type",
# #             "width": 120
# #         },
# #         {
# #             "label": "Particulars",
# #             "fieldname": "receipts_particulars",
# #             "fieldtype": "Data",
# #             "width": 300
# #         },
# #         {
# #             "label": "Amount",
# #             "fieldname": "receipt_amount",
# #             "fieldtype": "Currency",
# #             "width": 120
# #         },
# #         {
# #             "label": "Cash",
# #             "fieldname": "receipt_cash",
# #             "fieldtype": "Currency",
# #             "width": 120
# #         },
# #         {
# #             "label": "Bank",
# #             "fieldname": "receipt_bank",
# #             "fieldtype": "Currency",
# #             "width": 120
# #         },

# #         # CR. (Payments)
# #         {
# #             "label": "Date",
# #             "fieldname": "payment_posting_date",
# #             "fieldtype": "Date",
# #             "width": 90
# #         },
# #         {
# #             "label": "V.No.",
# #             "fieldname": "payments_voucher_no",
# #             "fieldtype": "Dynamic Link",
# #             "options": "payments_voucher_type",
# #             "width": 120
# #         },
# #         {
# #             "label": "Particulars",
# #             "fieldname": "payments_particulars",
# #             "fieldtype": "Data",
# #             "width": 300
# #         },
# #         {
# #             "label": "Cheque No",
# #             "fieldname": "cheque_no",
# #             "fieldtype": "Data",
# #             "width": 150
# #         },
# #         {
# #             "label": "Amount",
# #             "fieldname": "payment_amount",
# #             "fieldtype": "Currency",
# #             "width": 120
# #         },
# #         {
# #             "label": "Cash",
# #             "fieldname": "payment_cash",
# #             "fieldtype": "Currency",
# #             "width": 120
# #         },
# #         {
# #             "label": "Bank",
# #             "fieldname": "payment_bank",
# #             "fieldtype": "Currency",
# #             "width": 120
# #         },
# #     ]
# # def get_data(filters):
# #     company = filters["company"]
# #     from_date = getdate(filters["from_date"])
# #     to_date = getdate(filters["to_date"])

# #     conditions = """
# #         gle.company = %(company)s
# #         AND gle.is_cancelled = 0
# #         AND acc.account_type IN ('Cash', 'Bank')
# #         AND acc.is_group = 0
# #     """

# #     values = {
# #         "company": company,
# #         "from_date": from_date,
# #         "to_date": to_date
# #     }

# #     # Optional account filter
# #     if filters.get("account"):
# #         conditions += " AND gle.account = %(account)s"
# #         values["account"] = filters.account

# #     # Optional cost center filter
# #     if filters.get("cost_center"):
# #         conditions += " AND gle.cost_center = %(cost_center)s"
# #         values["cost_center"] = filters.cost_center

# #     # --------------------------------------------------
# #     # 1. OPENING BALANCE
# #     # --------------------------------------------------

# #     opening = frappe.db.sql(
# #         f"""
# #         SELECT
# #             COALESCE(SUM(
# #                 CASE
# #                     WHEN acc.account_type = 'Cash'
# #                     THEN gle.debit - gle.credit
# #                     ELSE 0
# #                 END
# #             ), 0) AS cash_balance,

# #             COALESCE(SUM(
# #                 CASE
# #                     WHEN acc.account_type = 'Bank'
# #                     THEN gle.debit - gle.credit
# #                     ELSE 0
# #                 END
# #             ), 0) AS bank_balance

# #         FROM `tabGL Entry` gle
# #         INNER JOIN `tabAccount` acc
# #             ON acc.name = gle.account

# #         WHERE
# #             {conditions}
# #             AND gle.posting_date < %(from_date)s
# #         """,
# #         values,
# #         as_dict=True
# #     )[0]

# #     opening_cash = flt(opening.cash_balance)
# #     opening_bank = flt(opening.bank_balance)

# #     # --------------------------------------------------
# #     # 2. RECEIPTS AND PAYMENTS FROM GL ENTRY
# #     # --------------------------------------------------

# #     entries = frappe.db.sql(
# #         f"""
# #         SELECT
# #             gle.posting_date,
# #             gle.voucher_type,
# #             gle.voucher_no,

# #             MAX(gle.remarks) AS remarks,
# #             MAX(gle.against) AS against,
# #             MAX(gle.party) AS party,

# #             SUM(
# #                 CASE
# #                     WHEN acc.account_type = 'Cash'
# #                     THEN gle.debit
# #                     ELSE 0
# #                 END
# #             ) AS receipt_cash,

# #             SUM(
# #                 CASE
# #                     WHEN acc.account_type = 'Bank'
# #                     THEN gle.debit
# #                     ELSE 0
# #                 END
# #             ) AS receipt_bank,

# #             SUM(gle.debit) AS receipt_amount,

# #             SUM(
# #                 CASE
# #                     WHEN acc.account_type = 'Cash'
# #                     THEN gle.credit
# #                     ELSE 0
# #                 END
# #             ) AS payment_cash,

# #             SUM(
# #                 CASE
# #                     WHEN acc.account_type = 'Bank'
# #                     THEN gle.credit
# #                     ELSE 0
# #                 END
# #             ) AS payment_bank,

# #             SUM(gle.credit) AS payment_amount,

# #             MAX(pe.reference_no) AS cheque_no

# #         FROM `tabGL Entry` gle

# #         INNER JOIN `tabAccount` acc
# #             ON acc.name = gle.account

# #         LEFT JOIN `tabPayment Entry` pe
# #             ON gle.voucher_type = 'Payment Entry'
# #             AND gle.voucher_no = pe.name

# #         WHERE
# #             {conditions}
# #             AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s

# #         GROUP BY
# #             gle.posting_date,
# #             gle.voucher_type,
# #             gle.voucher_no

# #         ORDER BY
# #             gle.posting_date,
# #             gle.voucher_type,
# #             gle.voucher_no
# #         """,
# #         values,
# #         as_dict=True
# #     )

# #     # --------------------------------------------------
# #     # 3. PREPARE RECEIPT AND PAYMENT ROWS
# #     # --------------------------------------------------

# #     receipts = []
# #     payments = []

# #     for row in entries:

# #         particulars = (
# #             row.party
# #             or row.against
# #             or row.remarks
# #             or row.voucher_type
# #         )

# #         # DR - RECEIPTS
# #         if flt(row.receipt_amount) > 0:
# #             receipts.append({
# #                 "posting_date": row.posting_date,
# #                 "receipts_voucher_type": row.voucher_type,
# #                 "receipts_voucher_no": row.voucher_no,
# #                 "receipts_particulars": particulars,
# #                 "receipt_amount": flt(row.receipt_amount),
# #                 "receipt_cash": flt(row.receipt_cash),
# #                 "receipt_bank": flt(row.receipt_bank)
# #             })

# #         # CR - PAYMENTS
# #         if flt(row.payment_amount) > 0:
# #             payments.append({
# #                 "payment_posting_date": row.posting_date,
# #                 "payments_voucher_type": row.voucher_type,
# #                 "payments_voucher_no": row.voucher_no,
# #                 "payments_particulars": particulars,
# #                 "cheque_no": row.cheque_no or "",
# #                 "payment_amount": flt(row.payment_amount),
# #                 "payment_cash": flt(row.payment_cash),
# #                 "payment_bank": flt(row.payment_bank)
# #             })

# #     # --------------------------------------------------
# #     # 4. OPENING BALANCE ROW
# #     # --------------------------------------------------

# #     data = []

# #     opening_row = {
# #         "receipts_particulars": _("Opening Balance"),
# #         "payment_posting_date": None,
# #         "payments_particulars": "",
# #         "cheque_no": ""
# #     }

# #     if opening_cash >= 0:
# #         opening_row["receipt_cash"] = opening_cash
# #     else:
# #         opening_row["payment_cash"] = abs(opening_cash)

# #     if opening_bank >= 0:
# #         opening_row["receipt_bank"] = opening_bank
# #     else:
# #         opening_row["payment_bank"] = abs(opening_bank)

# #     opening_row["receipt_amount"] = max(opening_cash, 0) + max(opening_bank, 0)
# #     opening_row["payment_amount"] = abs(min(opening_cash, 0)) + abs(min(opening_bank, 0))

# #     data.append(opening_row)

# #     # --------------------------------------------------
# #     # 5. DISPLAY RECEIPTS AND PAYMENTS SIDE BY SIDE
# #     # --------------------------------------------------

# #     total_rows = max(len(receipts), len(payments))

# #     for i in range(total_rows):

# #         row = {}

# #         if i < len(receipts):
# #             row.update(receipts[i])

# #         if i < len(payments):
# #             row.update(payments[i])

# #         data.append(row)

# #     # --------------------------------------------------
# #     # 6. CLOSING BALANCE
# #     # --------------------------------------------------

# #     total_receipt_cash = sum(flt(r.get("receipt_cash")) for r in receipts)
# #     total_receipt_bank = sum(flt(r.get("receipt_bank")) for r in receipts)

# #     total_payment_cash = sum(flt(r.get("payment_cash")) for r in payments)
# #     total_payment_bank = sum(flt(r.get("payment_bank")) for r in payments)

# #     closing_cash = opening_cash + total_receipt_cash - total_payment_cash
# #     closing_bank = opening_bank + total_receipt_bank - total_payment_bank

# #     closing_row = {
# #         "receipts_particulars": _("Closing Balance"),
# #         "payment_posting_date": None,
# #         "payments_particulars": "",
# #         "cheque_no": ""
# #     }

# #     if closing_cash >= 0:
# #         closing_row["receipt_cash"] = closing_cash
# #     else:
# #         closing_row["payment_cash"] = abs(closing_cash)

# #     if closing_bank >= 0:
# #         closing_row["receipt_bank"] = closing_bank
# #     else:
# #         closing_row["payment_bank"] = abs(closing_bank)

# #     closing_row["receipt_amount"] = max(closing_cash, 0) + max(closing_bank, 0)
# #     closing_row["payment_amount"] = abs(min(closing_cash, 0)) + abs(min(closing_bank, 0))

# #     data.append(closing_row)

# #     return data

# import frappe
# from frappe import _
# from frappe.utils import flt, getdate


# def execute(filters=None):
#     filters = frappe._dict(filters or {})

#     validate_filters(filters)

#     columns = get_columns()
#     data = get_data(filters)

#     # Suppress the default report total row
#     return columns, data, None, None, None, 1


# def validate_filters(filters):
#     if not filters.get("company"):
#         frappe.throw(_("Please select Company"))

#     if not filters.get("from_date"):
#         frappe.throw(_("Please select From Date"))

#     if not filters.get("to_date"):
#         frappe.throw(_("Please select To Date"))

#     if getdate(filters.from_date) > getdate(filters.to_date):
#         frappe.throw(_("From Date cannot be greater than To Date"))


# def get_columns():
#     return [
#         # DR. (Receipts)
#         {
#             "label": "Date",
#             "fieldname": "receipts_posting_date",
#             "fieldtype": "Date",
#             "width": 90
#         },
#         {
#             "label": "V.No.",
#             "fieldname": "receipts_voucher_no",
#             "fieldtype": "Dynamic Link",
#             "options": "receipts_voucher_type",
#             "width": 120
#         },
#         {
#             "label": "Particulars",
#             "fieldname": "receipts_particulars",
#             "fieldtype": "Data",
#             "width": 300
#         },
#         {
#             "label": "Amount",
#             "fieldname": "receipt_amount",
#             "fieldtype": "Float",
#             "width": 120
#         },
#         {
#             "label": "Cash",
#             "fieldname": "receipt_cash",
#             "fieldtype": "Float",
#             "width": 120
#         },
#         {
#             "label": "Bank",
#             "fieldname": "receipt_bank",
#             "fieldtype": "Float",
#             "width": 120
#         },

#         # CR. (Payments)
#         {
#             "label": "Date",
#             "fieldname": "payment_posting_date",
#             "fieldtype": "Date",
#             "width": 90
#         },
#         {
#             "label": "V.No.",
#             "fieldname": "payments_voucher_no",
#             "fieldtype": "Dynamic Link",
#             "options": "payments_voucher_type",
#             "width": 120
#         },
#         {
#             "label": "Particulars",
#             "fieldname": "payments_particulars",
#             "fieldtype": "Data",
#             "width": 300
#         },
#         {
#             "label": "Cheque No",
#             "fieldname": "cheque_no",
#             "fieldtype": "Data",
#             "width": 150
#         },
#         {
#             "label": "Amount",
#             "fieldname": "payment_amount",
#             "fieldtype": "Float",
#             "width": 120
#         },
#         {
#             "label": "Cash",
#             "fieldname": "payment_cash",
#             "fieldtype": "Float",
#             "width": 120
#         },
#         {
#             "label": "Bank",
#             "fieldname": "payment_bank",
#             "fieldtype": "Float",
#             "width": 120
#         }
#     ]


# def get_data(filters):

#     company = filters.company
#     from_date = getdate(filters.from_date)
#     to_date = getdate(filters.to_date)

#     conditions = """
#         gle.company = %(company)s
#         AND gle.is_cancelled = 0
#         AND acc.is_group = 0
#     """

#     values = {
#         "company": company,
#         "from_date": from_date,
#         "to_date": to_date
#     }

#     if filters.get("account"):
#         conditions += """
#             AND gle.account = %(account)s
#         """
#         values["account"] = filters.account

#     if filters.get("cost_center"):
#         conditions += """
#             AND gle.cost_center = %(cost_center)s
#         """
#         values["cost_center"] = filters.cost_center

#     # --------------------------------------------------
#     # 1. OPENING BALANCE
#     # Include previous entries and GL opening entries
#     # --------------------------------------------------

#     opening = frappe.db.sql(
#         f"""
#         SELECT
#             COALESCE(SUM(
#                 CASE
#                     WHEN acc.account_type = 'Cash'
#                     THEN gle.debit - gle.credit
#                     ELSE 0
#                 END
#             ), 0) AS opening_cash,

#             COALESCE(SUM(
#                 CASE
#                     WHEN acc.account_type = 'Bank'
#                     THEN gle.debit - gle.credit
#                     ELSE 0
#                 END
#             ), 0) AS opening_bank

#         FROM `tabGL Entry` gle

#         INNER JOIN `tabAccount` acc
#             ON acc.name = gle.account

#         WHERE
#             {conditions}
#             AND (
#                 gle.posting_date < %(from_date)s
#                 OR gle.is_opening = 'Yes'
#             )
#         """,
#         values,
#         as_dict=True
#     )
#     # frappe.throw(str(opening))

#     opening_cash = flt(opening[0].opening_cash)
#     opening_bank = flt(opening[0].opening_bank)
#     total=opening_cash+opening_bank

#     data = []

#     # Opening Balance row
#     opening_row = {
#         "receipts_posting_date":"",
#         "receipts_voucher_no":"",
#         "receipts_particulars": _("Opening Balance"),
#         "receipt_amount":total,
#         "receipt_cash": opening_cash if opening_cash > 0 else None,
#         "receipt_bank": opening_bank if opening_bank > 0 else None,

  
#     }

#     data.append(opening_row)

#     receipt = frappe.db.sql(
#         f"""
#         SELECT
#             gle.posting_date,
#             gle.voucher_type,
#             gle.voucher_no,

#             MAX(gle.party) AS party,
#             MAX(gle.against) AS against_account,
#             MAX(gle.remarks) AS remarks,

#             COALESCE(SUM(
#                 CASE
#                     WHEN acc.account_type != 'Bank'
#                     THEN gle.credit
#                     ELSE 0
#                 END
#             ), 0) AS receipt_cash,

#             COALESCE(SUM(
#                 CASE
#                     WHEN acc.account_type = 'Bank'
#                     THEN gle.credit
#                     ELSE 0
#                 END
#             ), 0) AS receipt_bank

#         FROM `tabGL Entry` gle

#         INNER JOIN `tabAccount` acc
#             ON acc.name = gle.account

#         WHERE
#             {conditions}
#             AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s
#             AND IFNULL(gle.is_opening, 'No') != 'Yes'
#             AND gle.credit > 0

#         GROUP BY
#             gle.posting_date,
#             gle.voucher_type,
#             gle.voucher_no

#         ORDER BY
#             gle.posting_date,
#             gle.voucher_type,
#             gle.voucher_no
#         """,
#         values,
#         as_dict=True
#     )

#     receipt_rows = []

#     total_receipt_cash = 0
#     total_receipt_bank = 0

#     for row in receipt:

#         receipt_cash = flt(row.receipt_cash)
#         receipt_bank = flt(row.receipt_bank)

#         receipt_amount = receipt_cash 

#         total_receipt_cash += receipt_cash
#         total_receipt_bank += receipt_bank

#         particulars = (
#             row.party
#             or row.remarks
#             or row.against_account
#             or row.voucher_type
#         )

#         receipt_rows.append({
#             "receipts_posting_date": row.posting_date,
#             "receipts_voucher_type": row.voucher_type,
#             "receipts_voucher_no": row.voucher_no,
#             "receipts_particulars": particulars,

#             "receipt_amount": receipt_amount,
#             "receipt_cash": receipt_cash or None,
#             "receipt_bank": receipt_bank or None
#         })
#     payment = frappe.db.sql(
#         f"""
#         SELECT
#             gle.posting_date,
#             gle.voucher_type,
#             gle.voucher_no,

#             MAX(gle.party) AS party,
#             MAX(gle.against) AS against_account,
#             MAX(gle.remarks) AS remarks,

#             COALESCE(SUM(
#                 CASE
#                     WHEN acc.account_type != 'Bank'
#                     THEN gle.credit
#                     ELSE 0
#                 END
#             ), 0) AS payment_cash,

#             COALESCE(SUM(
#                 CASE
#                     WHEN acc.account_type = 'Bank'
#                     THEN gle.credit
#                     ELSE 0
#                 END
#             ), 0) AS payment_bank,

#             COALESCE(
#                 NULLIF(MAX(je.cheque_no), ''),
#                 MAX(je.mode_of_payment)
#             ) AS cheque_no

#         FROM `tabGL Entry` gle

#         INNER JOIN `tabAccount` acc
#             ON acc.name = gle.account

#         INNER JOIN `tabJournal Entry` je
#             ON gle.voucher_no = je.name
        
#         WHERE
#             {conditions}
#             AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s
#             AND IFNULL(gle.is_opening, 'No') != 'Yes'
#             AND gle.credit > 0

#         GROUP BY
#             gle.posting_date,
#             gle.voucher_type,
#             gle.voucher_no

#         ORDER BY
#             gle.posting_date,
#             gle.voucher_type,
#             gle.voucher_no
#         """,
#         values,
#         as_dict=True
#     )

#     payment_rows = []

#     total_payment_cash = 0
#     total_payment_bank = 0

#     for row in payment:

#         payment_cash = flt(row.payment_cash)
#         payment_bank = flt(row.payment_bank)

#         payment_amount = payment_cash + payment_bank

#         total_payment_cash += payment_cash
#         total_payment_bank += payment_bank

#         particulars = (
#             row.party
#             or row.remarks
#             or row.against_account
#             or row.voucher_type
#         )

#         payment_rows.append({
#             "payment_posting_date": row.posting_date,
#             "payments_voucher_type": row.voucher_type,
#             "payments_voucher_no": row.voucher_no,
#             "payments_particulars": particulars,
#             "cheque_no": row.cheque_no,

#             "payment_amount": payment_amount,
#             "payment_cash": payment_cash or None,
#             "payment_bank": payment_bank or None
#         })
    

  
   

#      combined_rows = []

#     total_rows = max(
#         len(receipt_rows),
#         len(payment_rows)
#     )

#     for i in range(total_rows):

#         row = {}

#         if i < len(receipt_rows):
#             row.update(receipt_rows[i])

#         if i < len(payment_rows):
#             row.update(payment_rows[i])

#         combined_rows.append(row)

#     # Opening Balance first, followed by side-by-side rows
#     return data + combined_rows

import frappe
from frappe import _
from frappe.utils import flt, getdate


def execute(filters=None):
    filters = frappe._dict(filters or {})

    validate_filters(filters)

    columns = get_columns()
    data = get_data(filters)

    # Suppress the default report total row
    return columns, data, None, None, None, 1


def validate_filters(filters):
    if not filters.get("company"):
        frappe.throw(_("Please select Company"))

    if not filters.get("from_date"):
        frappe.throw(_("Please select From Date"))

    if not filters.get("to_date"):
        frappe.throw(_("Please select To Date"))



    if getdate(filters.from_date) > getdate(filters.to_date):
        frappe.throw(_("From Date cannot be greater than To Date"))


def get_columns():
    return [
        # DR. (Receipts)
        {
            "label": "Date",
            "fieldname": "receipts_posting_date",
            "fieldtype": "Date",
            "width": 90
        },
        {
            "label": "V.No.",
            "fieldname": "receipts_voucher_no",
            "fieldtype": "Dynamic Link",
            "options": "receipts_voucher_type",
            "width": 120
        },
        {
            "label": "Particulars",
            "fieldname": "receipts_particulars",
            "fieldtype": "Data",
            "width": 300
        },
        {
            "label": "Amount",
            "fieldname": "receipt_amount",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Cash",
            "fieldname": "receipt_cash",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Bank",
            "fieldname": "receipt_bank",
            "fieldtype": "Float",
            "width": 120
        },

        # CR. (Payments)
        {
            "label": "Date",
            "fieldname": "payment_posting_date",
            "fieldtype": "Date",
            "width": 90
        },
        {
            "label": "V.No.",
            "fieldname": "payments_voucher_no",
            "fieldtype": "Dynamic Link",
            "options": "payments_voucher_type",
            "width": 120
        },
        {
            "label": "Particulars",
            "fieldname": "payments_particulars",
            "fieldtype": "Data",
            "width": 300
        },
        {
            "label": "Cheque No",
            "fieldname": "cheque_no",
            "fieldtype": "Data",
            "width": 150
        },
        {
            "label": "Amount",
            "fieldname": "payment_amount",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Cash",
            "fieldname": "payment_cash",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Bank",
            "fieldname": "payment_bank",
            "fieldtype": "Float",
            "width": 120
        }
    ]


def get_data(filters):

    company = filters.company
    from_date = getdate(filters.from_date)
    to_date = getdate(filters.to_date)
    fiscal_year = filters.fiscal_year

    conditions = """
        gle.company = %(company)s
        AND gle.is_cancelled = 0
        AND acc.is_group = 0
        AND gle.fiscal_year = %(fiscal_year)s
    """

    values = {
        "company": company,
        "from_date": from_date,
        "to_date": to_date,
        "fiscal_year": fiscal_year
    }

    if filters.get("account"):
        conditions += """
            AND gle.account = %(account)s
        """
        values["account"] = filters.account

    if filters.get("cost_center"):
        conditions += """
            AND gle.cost_center = %(cost_center)s
        """
        values["cost_center"] = filters.cost_center

    data = []

    # --------------------------------------------------
    # 1. OPENING BALANCE
    # Cash and Bank accounts only
    # --------------------------------------------------

    opening = frappe.db.sql(
        f"""
        SELECT
            COALESCE(SUM(
                CASE
                    WHEN acc.account_type = 'Cash'
                    THEN gle.debit - gle.credit
                    ELSE 0
                END
            ), 0) AS opening_cash,

            COALESCE(SUM(
                CASE
                    WHEN acc.account_type = 'Bank'
                    THEN gle.debit - gle.credit
                    ELSE 0
                END
            ), 0) AS opening_bank

        FROM `tabGL Entry` gle

        INNER JOIN `tabAccount` acc
            ON acc.name = gle.account

        WHERE
            {conditions}
            AND (
                gle.posting_date < %(from_date)s
                OR gle.is_opening = 'Yes'

            )
        """,
        values,
        as_dict=True
    )

    opening_cash = flt(opening[0].opening_cash)
    opening_bank = flt(opening[0].opening_bank)

    opening_total = opening_cash + opening_bank

    opening_row = {
        "receipts_posting_date": None,
        "receipts_voucher_no": None,
        "receipts_voucher_type": None,
        "receipts_particulars": _("Opening Balance"),
        "receipt_amount": opening_total,
        "receipt_cash": opening_cash,
        "receipt_bank": opening_bank
    }

    data.append(opening_row)

    # --------------------------------------------------
    # 2. RECEIPTS
    # Other account types except Cash and Bank
    # --------------------------------------------------

    # receipt = frappe.db.sql(
    #     f"""
    #     SELECT
    #         gle.posting_date,
    #         gle.voucher_type,
    #         gle.voucher_no,
    #         MAX(gle.party) AS party,
    #         MAX(gle.against) AS against_account,
    #         MAX(gle.remarks) AS remarks,
    #         COALESCE(SUM(
    #             CASE
    #                 WHEN acc.account_type = 'Cash'
    #                 THEN gle.debit
    #                 ELSE 0
    #             END
    #         ), 0) AS receipt_cash,
    #         COALESCE(SUM(
    #             CASE
    #                 WHEN acc.account_type = 'Bank'
    #                 THEN gle.debit
    #                 ELSE 0
    #             END
    #         ), 0) AS receipt_bank
    #     FROM `tabGL Entry` gle
    #     INNER JOIN `tabAccount` acc
    #         ON acc.name = gle.account

    #     WHERE
    #         {conditions}
    #         AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s
    #         AND gle.is_opening = 'No'

    #         AND gle.credit > 0
           

    #     GROUP BY
    #         gle.posting_date,
    #         gle.voucher_type,
    #         gle.voucher_no

    #     ORDER BY
    #         gle.posting_date ASC,
    #         gle.voucher_type,
    #         gle.voucher_no
    #     """,
    #     values,
    #     as_dict=True
    # )

    receipt = frappe.db.sql(
        f"""
        SELECT
            gle.posting_date,
            gle.voucher_type,
            gle.voucher_no,
            MAX(gle.party) AS party,
            MAX(gle.against) AS against_account,
            MAX(gle.remarks) AS remarks,

            COALESCE(SUM(
                CASE
                    WHEN acc.parent_account IN (
                        '6 e - Others - RBA',
                        '5 - Revenue Receipts/Remittances - RBA',
                        '7 - Personal Advances - RBA',
                        '6 a - GPF: Employees Contribution - RBA',
                        '6 b - Govt. Insurance Scheme - RBA',
                        '6 d - Loans from Fin. Instts. - RBA',
                        '9 c - PW Advances - RBA',
                        '9 f - Other Deposits - RBA'
                    )
                    THEN gle.credit
                    ELSE 0
                END
            ), 0) AS receipt_cash,

            COALESCE(SUM(
                CASE
                    WHEN gle.account = '80.02 - Bank Transactions DK - RBA'
                    THEN gle.credit
                    ELSE 0
                END
            ), 0) AS receipt_bank

        FROM `tabGL Entry` gle

        INNER JOIN `tabAccount` acc
            ON acc.name = gle.account

        WHERE
            {conditions}
            AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s
            AND gle.is_opening = 'No'
            AND gle.is_cancelled = 0
            AND gle.credit > 0

            AND (
                acc.parent_account IN (
                    '6 e - Others - RBA',
                    '5 - Revenue Receipts/Remittances - RBA',
                    '7 - Personal Advances - RBA',
                    '6 a - GPF: Employees Contribution - RBA',
                    '6 b - Govt. Insurance Scheme - RBA',
                    '6 d - Loans from Fin. Instts. - RBA',
                    '9 c - PW Advances - RBA',
                    '9 f - Other Deposits - RBA'
                )
                OR gle.account = '80.02 - Bank Transactions DK - RBA'
            )

        GROUP BY
            gle.posting_date,
            gle.voucher_type,
            gle.voucher_no

        ORDER BY
            gle.posting_date ASC,
            gle.voucher_type,
            gle.voucher_no
        """,
        values,
        as_dict=True
    )

    receipt_rows = []

    for row in receipt:

        receipt_cash = flt(row.receipt_cash)

        particulars = (
            row.party
            or row.remarks
            or row.against_account
            or row.voucher_type
        )

        receipt_rows.append({
            "receipts_posting_date": row.posting_date,
            "receipts_voucher_type": row.voucher_type,
            "receipts_voucher_no": row.voucher_no,
            "receipts_particulars": particulars,
            "receipt_amount": receipt_cash,
            "receipt_cash": receipt_cash,
            "receipt_bank": 0
        })

    # --------------------------------------------------
    # 3. PAYMENTS
    # Cash and Bank accounts only
    # --------------------------------------------------

    payment = frappe.db.sql(
        f"""
        SELECT
            gle.posting_date,
            gle.voucher_type,
            gle.voucher_no,

            MAX(gle.party) AS party,
            MAX(gle.against) AS against_account,
            MAX(gle.remarks) AS remarks,

            COALESCE(SUM(
                CASE
                    WHEN acc.account_type != 'Bank'
                    THEN gle.credit
                    ELSE 0
                END
            ), 0) AS payment_cash,

            COALESCE(SUM(
                CASE
                    WHEN acc.account_type = 'Bank'
                    THEN gle.credit
                    ELSE 0
                END
            ), 0) AS payment_bank,

            COALESCE(
                NULLIF(MAX(je.cheque_no), ''),
                MAX(je.mode_of_payment)
            ) AS cheque_no

        FROM `tabGL Entry` gle

        INNER JOIN `tabAccount` acc
            ON acc.name = gle.account

        LEFT JOIN `tabJournal Entry` je
            ON gle.voucher_type = 'Journal Entry'
            AND gle.voucher_no = je.name

        WHERE
            {conditions}

            AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s

            AND IFNULL(gle.is_opening, 'No') != 'Yes'

            AND gle.credit > 0

        GROUP BY
            gle.posting_date,
            gle.voucher_type,
            gle.voucher_no

        ORDER BY
            gle.posting_date ASC,
            gle.voucher_type,
            gle.voucher_no
        """,
        values,
        as_dict=True
    )

    payment_rows = []

    for row in payment:

        payment_cash = flt(row.payment_cash)
        payment_bank = flt(row.payment_bank)

        payment_amount = payment_cash + payment_bank

        particulars = (
            row.party
            or row.remarks
            or row.against_account
            or row.voucher_type
        )

        payment_rows.append({
            "payment_posting_date": row.posting_date,
            "payments_voucher_type": row.voucher_type,
            "payments_voucher_no": row.voucher_no,
            "payments_particulars": particulars,
            "cheque_no": row.cheque_no,

            "payment_amount": payment_amount,
            "payment_cash": payment_cash,
            "payment_bank": payment_bank
        })

    # --------------------------------------------------
    # 4. COMBINE RECEIPTS AND PAYMENTS SIDE BY SIDE
    # --------------------------------------------------

    combined_rows = []

    total_rows = max(
        len(receipt_rows),
        len(payment_rows)
    )

    for i in range(total_rows):

        row = {}

        if i < len(receipt_rows):
            row.update(receipt_rows[i])

        if i < len(payment_rows):
            row.update(payment_rows[i])

        combined_rows.append(row)

    # Opening Balance first, followed by side-by-side rows
    return data + combined_rows
