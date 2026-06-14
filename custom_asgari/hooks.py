app_name = "custom_asgari"
app_title = "custom_asgari"
app_publisher = "custom"
app_description = "custom"
app_email = "cutom@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "custom_asgari",
# 		"logo": "/assets/custom_asgari/logo.png",
# 		"title": "custom_asgari",
# 		"route": "/custom_asgari",
# 		"has_permission": "custom_asgari.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/custom_asgari/css/custom_asgari.css"
# app_include_js = "/assets/custom_asgari/js/custom_asgari.js"

# include js, css files in header of web template
# web_include_css = "/assets/custom_asgari/css/custom_asgari.css"
# web_include_js = "/assets/custom_asgari/js/custom_asgari.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "custom_asgari/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Payment Entry": "public/js/payment_entry_custom.js"
}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "custom_asgari/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "custom_asgari.utils.jinja_methods",
# 	"filters": "custom_asgari.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "custom_asgari.install.before_install"
# after_install = "custom_asgari.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "custom_asgari.uninstall.before_uninstall"
# after_uninstall = "custom_asgari.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "custom_asgari.utils.before_app_install"
# after_app_install = "custom_asgari.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "custom_asgari.utils.before_app_uninstall"
# after_app_uninstall = "custom_asgari.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "custom_asgari.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "custom_asgari.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
    "Payment Entry": {
       "before_submit": "custom_asgari.custom_asgari.payment_entry.validate_and_set_future_payment"
    },
}


override_doctype_class = {
    "Bank Clearance": "custom_asgari.custom_asgari.bank_clearance.CustomBankClearance"
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"custom_asgari.tasks.all"
# 	],
# 	"daily": [
# 		"custom_asgari.tasks.daily"
# 	],
# 	"hourly": [
# 		"custom_asgari.tasks.hourly"
# 	],
# 	"weekly": [
# 		"custom_asgari.tasks.weekly"
# 	],
# 	"monthly": [
# 		"custom_asgari.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "custom_asgari.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "custom_asgari.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "custom_asgari.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "custom_asgari.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["custom_asgari.utils.before_request"]
# after_request = ["custom_asgari.utils.after_request"]

# Job Events
# ----------
# before_job = ["custom_asgari.utils.before_job"]
# after_job = ["custom_asgari.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"custom_asgari.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

fixtures = [
	"Custom Field",
	"Property Setter",
	{
		"dt": "DocType",
		"filters": [["name", "=", "Account"]]
	}
]
