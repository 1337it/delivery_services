# Copyright (c) 2025, Delivery Team and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Driver(Document):
	def before_save(self):
		# Auto-generate driver code if not set
		if not self.driver_code:
			self.driver_code = self.name

	def validate(self):
		# Validate license expiry
		if self.license_expiry_date:
			from frappe.utils import getdate, add_days
			today = getdate()
			expiry_alert_days = frappe.db.get_single_value("Delivery Settings", "document_expiry_alert_days") or 30

			if self.license_expiry_date < today:
				frappe.msgprint(f"License for {self.driver_name} has expired!", indicator="red", alert=True)
			elif self.license_expiry_date <= add_days(today, expiry_alert_days):
				days_left = (getdate(self.license_expiry_date) - today).days
				frappe.msgprint(f"License for {self.driver_name} expires in {days_left} days!", indicator="orange", alert=True)
