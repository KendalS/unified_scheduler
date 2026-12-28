app_name = "unified_scheduler"
app_title = "Unified Scheduler"
app_publisher = "K Scott"
app_description = "A planning scheduler app for Build, Install, Maintain and Rent"
app_email = "kendal.scott@gmail.com"
app_license = "gpl-3.0"

after_install = "unified_scheduler.setup.install.after_install"
after_migrate = "unified_scheduler.setup.install.after_migrate"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "unified_scheduler",
# 		"logo": "/assets/unified_scheduler/images/scheduler-icon.svg",
# 		"title": "Unified Scheduler",
# 		"route": "/unified_scheduler",
# 		"has_permission": "unified_scheduler.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `unified_scheduler/dock/unified_scheduler/unified_scheduler.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/unified_scheduler/css/unified_scheduler.css"
# app_include_js = "/assets/unified_scheduler/js/unified_scheduler.js"

# include js, css files in header of web template
# web_include_css = "/assets/unified_scheduler/css/unified_scheduler.css"
# web_include_js = "/assets/unified_scheduler/js/unified_scheduler.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "unified_scheduler/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "unified_scheduler/public/icons.svg"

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
# 	"methods": "unified_scheduler.utils.jinja_methods",
# 	"filters": "unified_scheduler.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "unified_scheduler.install.before_install"
# after_install = "unified_scheduler.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "unified_scheduler.uninstall.before_uninstall"
# after_uninstall = "unified_scheduler.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "unified_scheduler.utils.before_app_install"
# after_app_install = "unified_scheduler.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "unified_scheduler.utils.before_app_uninstall"
# after_app_uninstall = "unified_scheduler.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "unified_scheduler.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "unified_scheduler.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "unified_scheduler.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["unified_scheduler.search.awesomebar_results"]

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

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"unified_scheduler.tasks.all"
# 	],
# 	"daily": [
# 		"unified_scheduler.tasks.daily"
# 	],
# 	"hourly": [
# 		"unified_scheduler.tasks.hourly"
# 	],
# 	"weekly": [
# 		"unified_scheduler.tasks.weekly"
# 	],
# 	"monthly": [
# 		"unified_scheduler.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "unified_scheduler.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "unified_scheduler.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "unified_scheduler.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "unified_scheduler.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["unified_scheduler.utils.before_request"]
# after_request = ["unified_scheduler.utils.after_request"]

# Job Events
# ----------
# before_job = ["unified_scheduler.utils.before_job"]
# after_job = ["unified_scheduler.utils.after_job"]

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
# 	"unified_scheduler.auth.validate"
# ]

# on_social_login = "unified_scheduler.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []



add_to_apps_screen = [{"name": "unified_scheduler", "logo": "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NCA2NCIgZmlsbD0ibm9uZSI+PHJlY3Qgd2lkdGg9IjY0IiBoZWlnaHQ9IjY0IiByeD0iMTYiIGZpbGw9IiMyNTYzRUIiLz48cmVjdCB4PSIxNCIgeT0iMTgiIHdpZHRoPSIyNCIgaGVpZ2h0PSI3IiByeD0iMy41IiBmaWxsPSIjRjU5RTBCIi8+PHJlY3QgeD0iMjIiIHk9IjI5IiB3aWR0aD0iMjgiIGhlaWdodD0iNyIgcng9IjMuNSIgZmlsbD0iI0ZGRkZGRiIvPjxyZWN0IHg9IjE0IiB5PSI0MCIgd2lkdGg9IjIyIiBoZWlnaHQ9IjciIHJ4PSIzLjUiIGZpbGw9IiMxNEI4QTYiLz48bGluZSB4MT0iMzYiIHkxPSIxMyIgeDI9IjM2IiB5Mj0iNTEiIHN0cm9rZT0iI0VGNDQ0NCIgc3Ryb2tlLXdpZHRoPSIyLjUiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIvPjxjaXJjbGUgY3g9IjM2IiBjeT0iMTMiIHI9IjMiIGZpbGw9IiNFRjQ0NDQiLz48L3N2Zz4=", "title": "Unified Scheduler", "route": "/desk/unified-scheduler"}]


app_logo_url = "/assets/unified_scheduler/images/scheduler-icon.svg"
