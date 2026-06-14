import frappe
from frappe import _


def validate_and_set_future_payment(doc, method=None):
	"""
	قبل از سابمیت نهایی، حساب اسناد پرداختنی را ست کرده و از صحت انتساب پارتی مطمئن می‌شود.
	"""
	if doc.payment_type == "Pay" and doc.get("future_dated_payment") == 1:

		if not doc.bank_account:
			frappe.throw(_("لطفاً ابتدا بانک شرکت را انتخاب کنید."))

		bank_account = frappe.get_doc("Bank Account", doc.bank_account)

		if bank_account.payable_futdate_acc:
			doc.paid_from = bank_account.payable_futdate_acc

			if not doc.party_type or not doc.party:
				frappe.throw(
					_("برای پرداخت‌های اسناد پرداختنی، مشخص کردن نوع و نام طرف حساب الزامی است."))
		else:
			frappe.throw(
				_("حساب اسناد پرداختنی مدت‌دار برای بانک '{0}' تعریف نشده است.")
				.format(doc.bank_account)
			)
