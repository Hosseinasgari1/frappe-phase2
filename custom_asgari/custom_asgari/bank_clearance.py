import frappe
from frappe import _
from erpnext.accounts.doctype.bank_clearance.bank_clearance import BankClearance


class CustomBankClearance(BankClearance):

	@frappe.whitelist()
	def get_payment_entries(self):
		super(CustomBankClearance, self).get_payment_entries()

		conditions = {
			"docstatus": 1,
			"bank_account": self.bank_account,
			"future_dated_payment": 1,
			"payment_type": "Pay"
		}

		if self.from_date and self.to_date:
			conditions["posting_date"] = ["between", [self.from_date, self.to_date]]

		if not frappe.utils.cint(self.include_reconciled_entries):
			cleared_pes = frappe.get_all(
				"GL Entry",
				filters={"voucher_type": "Payment Entry", "remarks": ("like", "%[Clear FDP]%")},
				pluck="voucher_no"
			)
			if cleared_pes:
				conditions["name"] = ["not in", cleared_pes]

		future_payments = frappe.get_all(
			"Payment Entry",
			filters=conditions,
			fields=[
				"name as payment_entry",
				"posting_date as posting_date",
				"paid_amount as amount",
				"clearance_date as clearance_date",
				"reference_no as cheque_number",
				"reference_date as cheque_date",
				"party_name as against_account"
			]
		)

		existing_entries = [d.payment_entry for d in self.payment_entries]

		for entry in future_payments:
			if entry["payment_entry"] not in existing_entries:
				entry["amount"] = float(entry["amount"])
				entry["payment_document"] = "Payment Entry"
				self.append("payment_entries", entry)

	@frappe.whitelist()
	def update_clearance_date(self):
		super(CustomBankClearance, self).update_clearance_date()

		for row in self.get("payment_entries"):
			if row.clearance_date and row.payment_document == "Payment Entry":
				pe = frappe.get_doc("Payment Entry", row.payment_entry)

				if pe.get("future_dated_payment") == 1:
					is_cleared = frappe.db.exists(
						"GL Entry",
						{
							"voucher_type": "Payment Entry",
							"voucher_no": pe.name,
							"remarks": ("like", "%[Clear FDP]%")
						}
					)

					if not is_cleared:
						# نیازی به ارسال مبلغ از جدول نیست، از خود pe می‌خونیم
						self.create_clearance_gl_entries(pe, row.clearance_date)

	def create_clearance_gl_entries(self, pe, clearance_date):
		bank_account_info = frappe.db.get_value(
			"Bank Account",
			pe.bank_account,
			["account"],
			as_dict=True
		)

		if not bank_account_info or not bank_account_info.account:
			return

		final_bank_account = bank_account_info.account
		interim_account = pe.paid_from

		# 👈 گرفتن قطعی مبلغ پایه چک (ضد هک و ضد صفر شدن)
		amount = pe.base_paid_amount or pe.paid_amount

		cheque_no = pe.reference_no or pe.cheque_no or "N/A"
		remarks_text = _("برداشت وجه بابت اسناد پرداختنی شماره {0} [Clear FDP]").format(cheque_no)

		# ردیف اول سند: بدهکار کردن حساب واسط
		debit_entry = frappe.get_doc({
			"doctype": "GL Entry",
			"account": interim_account,
			"debit": amount,
			"debit_in_account_currency": amount,  # 👈 کلید حل مشکل 0.00
			"credit": 0,
			"credit_in_account_currency": 0,  # 👈 کلید حل مشکل 0.00
			"voucher_type": "Payment Entry",
			"voucher_no": pe.name,
			"reference_type": "Payment Entry",
			"reference_name": pe.name,
			"posting_date": clearance_date,
			"company": pe.company,
			"against": final_bank_account,
			"remarks": remarks_text
		})
		debit_entry.insert(ignore_permissions=True)

		# ردیف دوم سند: بستانکار کردن حساب بانک اصلی
		credit_entry = frappe.get_doc({
			"doctype": "GL Entry",
			"account": final_bank_account,
			"debit": 0,
			"debit_in_account_currency": 0,  # 👈 کلید حل مشکل 0.00
			"credit": amount,
			"credit_in_account_currency": amount,  # 👈 کلید حل مشکل 0.00
			"voucher_type": "Payment Entry",
			"voucher_no": pe.name,
			"reference_type": "Payment Entry",
			"reference_name": pe.name,
			"posting_date": clearance_date,
			"company": pe.company,
			"against": interim_account,
			"remarks": remarks_text
		})
		credit_entry.insert(ignore_permissions=True)

		frappe.db.commit()
