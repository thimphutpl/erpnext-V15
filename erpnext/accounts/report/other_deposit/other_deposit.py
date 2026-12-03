
# # import frappe


# # def execute(filters=None):
# #     filters = filters or {}

# #     columns = [
     
# #         {
# #             "label": "Party Type",
# #             "fieldname": "party_type",
# #             "fieldtype": "Data",
# #             "width": 120,
# #         },
# #         {
# #             "label": "Party",
# #             "fieldname": "party",
# #             "fieldtype": "Dynamic Link",
# #             "options": "party_type",
# #             "width": 200,
# #         },
# #         {
# #             "label": "Posting Date",
# #             "fieldname": "posting_date",
# #             "fieldtype": "Date",
# #             "width": 80,
# #         },
# #         {
# #             "label": "Voucher Type",
# #             "fieldname": "voucher_type",
# #             "fieldtype": "Data",
# #             "width": 120,
# #         },
# #         {
# #             "label": "Voucher No",
# #             "fieldname": "voucher_no",
# #             "fieldtype": "Dynamic Link",
# #             "options": "voucher_type",
# #             "width": 180,
# #         },

        
# #         {
# #             "label": "Opening Balance",
# #             "fieldname": "opening_balance",
# #             "fieldtype": "Currency",
# #             "width": 180,
# #         },
# #         {
# #             "label": "FY Balance",
# #             "fieldname": "fy_balance",
# #             "fieldtype": "Currency",
# #             "width": 180,
# #         },
       
  
# #         {
# #             "label": "Total Outstanding",
# #             "fieldname": "total_outstanding",
# #             "fieldtype": "Currency",
# #             "width": 120,
# #         },
# #         {
# #             "label":"Remarks",
# #             "fieldname":"remarks",
# #             "fieldtype": "Data",
# #             "width": 120,

# #         }
# #     ]

# #     conditions = [
# #       "gl.is_cancelled=0" 
# #     ]

# #     values = {}

# #     if filters.get("company"):
# #         conditions.append("gl.company = %(company)s")
# #         values["company"] = filters["company"]

# #     if filters.get("from_date"):
# #         conditions.append("gl.posting_date >= %(from_date)s")
# #         values["from_date"] = filters["from_date"]

# #     if filters.get("to_date"):
# #         conditions.append("gl.posting_date <= %(to_date)s")
# #         values["to_date"] = filters["to_date"]

# #     if filters.get("account"):
# #         conditions.append("gl.account = %(account)s")
# #         values["account"] = filters["account"]

# #     if filters.get("party_type"):
# #         conditions.append("gl.party_type = %(party_type)s")
# #         values["party_type"] = filters["party_type"]

# #     if filters.get("party"):
# #         conditions.append("gl.party = %(party)s")
# #         values["party"] = filters["party"]
# #     where_clause = " AND ".join(conditions)

# #     data = frappe.db.sql(
# # 		   f"""
# # 		   SELECT
# #                 gl.name,
# #                 gl.posting_date AS posting_date,
# #                 gl.account AS account,
# #                 gl.party_type AS party_type,
# #                 gl.party AS party,
# #                 gl.voucher_type as voucher_type,
# #                 gl.voucher_no as voucher_no,
# #                 gl.remarks as remarks,
# #                 CASE
# #                     WHEN gl.is_opening = 'Yes' THEN gl.credit - gl.debit
# #                     ELSE 0
# #                 END AS opening_balance,
# #                 gl.credit as fy_balance,
# #                 gl.credit-gl.debit as total_outstanding
# # 		   FROM `tabGL Entry` gl
# # 		   WHERE {where_clause}
# # 		   """,
# # 		   values,
# # 		   as_dict=True,
# # 	   )

# #     return columns, data


# import frappe


# def execute(filters=None):
#     filters = filters or {}

#     show_details = filters.get("show_details")

#     columns = [
#         {
#             "label": "Party Type",
#             "fieldname": "party_type",
#             "fieldtype": "Data",
#             "width": 165,
#         },
#         {
#             "label": "Party",
#             "fieldname": "party",
#             "fieldtype": "Dynamic Link",
#             "options": "party_type",
#             "width": 200,
#         },
#     ]

#     if show_details:
#         columns.extend([
#             {
#                 "label": "Posting Date",
#                 "fieldname": "posting_date",
#                 "fieldtype": "Date",
#                 "width": 100,
#             },
#             {
#                 "label": "Voucher Type",
#                 "fieldname": "voucher_type",
#                 "fieldtype": "Data",
#                 "width": 100,
#             },
#             {
#                 "label": "Voucher No",
#                 "fieldname": "voucher_no",
#                 "fieldtype": "Dynamic Link",
#                 "options": "voucher_type",
#                 "width": 100,
#             },
#         ])

#     columns.extend([
#         {
#             "label": "Opening Balance",
#             "fieldname": "opening_balance",
#             "fieldtype": "Currency",
#             "width": 200,
#         },
#         {
#             "label": "FY Balance",
#             "fieldname": "fy_balance",
#             "fieldtype": "Currency",
#             "width": 200,
#         },
#         {
#             "label": "Settlement",
#             "fieldname": "settlement",
#             "fieldtype": "Currency",
#             "width": 200,
#         },
#         {
#             "label": "Total Outstanding",
#             "fieldname": "total_outstanding",
#             "fieldtype": "Currency",
#             "width": 250,
#         },
#     ])

#     if show_details:
#         columns.append({
#             "label": "Remarks",
#             "fieldname": "remarks",
#             "fieldtype": "Data",
#             "width": 200,
#         })

#     conditions = ["gl.is_cancelled = 0"]
#     values = {}

#     if filters.get("company"):
#         conditions.append("gl.company = %(company)s")
#         values["company"] = filters["company"]

#     if filters.get("from_date"):
#         conditions.append("gl.posting_date >= %(from_date)s")
#         values["from_date"] = filters["from_date"]

#     if filters.get("to_date"):
#         conditions.append("gl.posting_date <= %(to_date)s")
#         values["to_date"] = filters["to_date"]

#     if filters.get("account"):
#         conditions.append("gl.account = %(account)s")
#         values["account"] = filters["account"]

#     if filters.get("party_type"):
#         conditions.append("gl.party_type = %(party_type)s")
#         values["party_type"] = filters["party_type"]

#     if filters.get("party"):
#         conditions.append("gl.party = %(party)s")
#         values["party"] = filters["party"]

#     where_clause = " AND ".join(conditions)

#     if show_details:
#         data = frappe.db.sql(
#             f"""
#             SELECT
#                 gl.party_type,
#                 gl.party,
#                 gl.posting_date,
#                 gl.voucher_type,
#                 gl.voucher_no,
#                 CASE
#                     WHEN gl.is_opening = 'Yes'
#                     THEN gl.credit - gl.debit
#                     ELSE 0
#                 END AS opening_balance,
#                 gl.credit AS fy_balance,
#                 CASE
#                     WHEN gl.is_opening != 'Yes' AND gl.debit > 0
#                     THEN gl.debit
#                     ELSE 0
#                 END AS settlement,
#                 SUM(gl.credit - gl.debit) OVER (
#                     PARTITION BY gl.party_type, gl.party
#                     ORDER BY gl.posting_date, gl.creation, gl.name
#                     ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
#                 ) AS total_outstanding,
#                 gl.remarks
#             FROM `tabGL Entry` gl
#             WHERE {where_clause}
#             ORDER BY
#                 gl.party_type,
#                 gl.party,
#                 gl.posting_date,
#                 gl.voucher_no
#             """,
#             values,
#             as_dict=True,
#         )

#     else:
#         data = frappe.db.sql(
#             f"""
#             SELECT
#                 gl.party_type,
#                 gl.party,
#                 SUM(
#                     CASE
#                         WHEN gl.is_opening = 'Yes'
#                         THEN gl.credit - gl.debit
#                         ELSE 0
#                     END
#                 ) AS opening_balance,
#                 SUM(gl.credit) AS fy_balance,
#                 SUM(
#                     CASE
#                         WHEN gl.is_opening != 'Yes'
#                          AND gl.debit > 0
#                         THEN gl.debit
#                         ELSE 0
#                     END
#                 ) AS settlement,
#                 SUM(gl.credit - gl.debit) AS total_outstanding
#             FROM `tabGL Entry` gl
#             WHERE {where_clause}
#             GROUP BY gl.party_type, gl.party
#             ORDER BY gl.party_type, gl.party
#             """,
#             values,
#             as_dict=True,
#         )

#     return columns, data

import frappe


def execute(filters=None):
    filters = filters or {}

    columns = [
        {
            "label": "Company",
            "fieldname": "company",
            "fieldtype": "Link",
            "options": "Company",
            "width": 200,
        },
     
        {
            "label": "Party Type",
            "fieldname": "party_type",
            "fieldtype": "Data",
            "width": 120,
        },
        {
            "label": "Party",
            "fieldname": "party",
            "fieldtype": "Dynamic Link",
            "options": "party_type",
            "width": 200,
        },
        {
            "label": "Account",
            "fieldname": "account",
            "fieldtype": "Link",
            "options": "Account",
            "width": 200,
        },
        {
            "label": "Posting Date",
            "fieldname": "posting_date",
            "fieldtype": "Date",
            "width": 80,
        },
     

        
        {
            "label": "Opening Balance",
            "fieldname": "opening_balance",
            "fieldtype": "Float",
            "width": 180,
        },
        {
            "label": "FY Balance",
            "fieldname": "fy_balance",
            "fieldtype": "Float",
            "width": 180,
        },
         {
            "label": "Settlement",
            "fieldname": "settlement",
            "fieldtype": "Float",
            "width": 200,
        },
       
  
        {
            "label": "Total Outstanding",
            "fieldname": "total_outstanding",
            "fieldtype": "Float",
            "width": 120,
        },
    ]

    conditions = [
        "me.is_cancelled = 0"
  
    ]

    values = {}

    if filters.get("company"):
        conditions.append("me.company = %(company)s")
        values["company"] = filters["company"]

    if filters.get("from_date"):
        conditions.append("me.posting_date >= %(from_date)s")
        values["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        conditions.append("me.posting_date <= %(to_date)s")
        values["to_date"] = filters["to_date"]

    if filters.get("account"):
        conditions.append("me.account = %(account)s")
        values["account"] = filters["account"]

    if filters.get("party_type"):
        conditions.append("me.party_type = %(party_type)s")
        values["party_type"] = filters["party_type"]

    if filters.get("party"):
        conditions.append("me.party = %(party)s")
        values["party"] = filters["party"]

    data = frappe.db.sql(
		   f"""
		   SELECT
                me.company AS company,
                me.name,
                me.posting_date AS posting_date,
                me.account AS account,
                me.party_type AS party_type,
                me.party AS party,
            
                CASE
                    WHEN me.is_opening = 1
                        AND me.posting_date <= %(to_date)s
                    THEN me.amount
                    ELSE 0
                END AS opening_balance,
                me.claim_amount AS settlement,
        
                CASE
                    WHEN me.is_opening = 0 THEN IFNULL(me.amount, 0)
                    ELSE 0
                END
                AS fy_balance,

                me.balance_amount AS total_outstanding
		   FROM `tabMOF Entry` me
		   WHERE {" AND ".join(conditions)}
		   """,
		   values,
		   as_dict=True,
	   )

    return columns, data



