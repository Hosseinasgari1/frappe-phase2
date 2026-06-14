frappe.ui.form.on("Payment Entry", {

    refresh: function(frm) {
        toggle_future_payment(frm);

        if (frm.doc.bank_account) {
            update_paid_from(frm);
        }
    },

    payment_type: function(frm) {
        toggle_future_payment(frm);

        if (frm.doc.payment_type !== "Pay") {
            frm.set_value("future_dated_payment", 0);
        }
    },

    bank_account: function(frm) {
        update_paid_from(frm);
    },

    future_dated_payment: function(frm) {
        update_paid_from(frm);
    }
});


function toggle_future_payment(frm) {

    frm.toggle_display(
        "future_dated_payment",
        frm.doc.payment_type === "Pay"
    );
}


async function update_paid_from(frm) {

    if (!frm.doc.bank_account) {
        return;
    }

    try {

        const bank = await frappe.db.get_doc(
            "Bank Account",
            frm.doc.bank_account
        );

        let target_account = null;

        if (frm.doc.future_dated_payment == 1) {
            target_account = bank.payable_futdate_acc;
        } else {
            target_account = bank.company_account;
        }

        if (!target_account) {
            return;
        }

        if (frm.doc.paid_from !== target_account) {

            frm.doc.paid_from = target_account;

            frm.refresh_field("paid_from");

            frm.dirty();
        }

    } catch (e) {

        console.error("Future Payment Error:", e);

        frappe.msgprint({
            title: __("Error"),
            indicator: "red",
            message: __("Unable to load Bank Account information.")
        });
    }
}
