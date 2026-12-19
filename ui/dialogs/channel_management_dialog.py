# channel_management_dialog.py
# pyright: reportAttributeAccessIssue=false, reportOptionalMemberAccess=false

"""Channel Management Dialog"""

from PySide6.QtWidgets import QDialog, QMessageBox
from ui.generated.channel_management_dialog_pyqt import Ui_Dialog
from ui.widgets.channel_selection_widget import ChannelSelectionWidget
from core.logger import get_component_logger
from PySide6.QtCore import Signal
from storage.user_data_validation import is_valid_email
from core import (
    get_user_data,
    update_channel_preferences,
    update_user_account,
)
from core.error_handling import handle_errors


class ChannelManagementDialog(QDialog):
    user_changed = Signal()

    def __init__(self, parent=None, user_id=None):
        """Initialize the object."""
        super().__init__(parent)
        try:
            self.setWindowTitle("Channel Settings")
            self.user_id = user_id
            self.ui = Ui_Dialog()
            self.ui.setupUi(self)
            # Add the channel widget to the group box layout
            self.channel_widget = ChannelSelectionWidget(self)
            layout = self.ui.groupBox_primary_channel.layout()
            # Remove any existing widgets
            for i in reversed(range(layout.count())):
                item = layout.itemAt(i)
                w = item.widget()
                if w:
                    w.setParent(None)
            layout.addWidget(self.channel_widget)
            self.channel_widget.sms_owner = self.user_id or ""
            self.channel_widget.whatsapp_owner = self.user_id or ""
            if self.user_id:

                @handle_errors(
                    "loading user channel data",
                    user_friendly=False,
                    default_return=None,
                )
                def load_user_channel_data():
                    user_data_result = get_user_data(self.user_id, "account")
                    account = user_data_result.get("account") or {}
                    prefs_result = get_user_data(self.user_id, "preferences")
                    prefs = prefs_result.get("preferences") or {}
                    channel = prefs.get("channel", {}).get("type", "email")
                    channel_lc = channel.lower()
                    channel_cap = "SMS" if channel_lc == "sms" else "WhatsApp" if channel_lc == "whatsapp" else channel_lc.capitalize()
                    # Always prepopulate all contact fields
                    email = account.get("email", "")
                    discord_id = account.get("discord_user_id", "")
                    timezone = account.get("timezone", "America/Regina")

                    self.channel_widget.set_contact_info(
                        email=email, discord_id=discord_id, timezone=timezone, phone=account.get("phone", "")
                    )
                    # Set the selected channel radio button
                    value = ""
                    if channel_lc == "email":
                        value = email
                    elif channel_lc == "whatsapp":
                        value = account.get("whatsapp_phone", "")
                    elif channel_lc == "sms":
                        value = account.get("phone", "")
                    elif channel_lc == "discord":
                        value = discord_id
                    self.channel_widget.set_selected_channel(channel_cap, value)
                    from core.channel_access import channel_allowed
                    from core.whatsapp_enrollment import whatsapp_user_for_phone
                    wa_allowed = channel_allowed(account, "whatsapp")
                    self.channel_widget.ui.radioButton_WhatsApp.setEnabled(wa_allowed)
                    self.channel_widget.ui.button_whatsapp_connect.setEnabled(wa_allowed)
                    self.channel_widget.ui.button_whatsapp_verify.setEnabled(wa_allowed)
                    self.channel_widget.ui.lineEdit_whatsapp_phone.setText(account.get("whatsapp_phone", ""))
                    wa_connected = whatsapp_user_for_phone(account.get("whatsapp_phone", ""), require_paid=False) == self.user_id
                    self.channel_widget.ui.button_whatsapp_disconnect.setEnabled(wa_connected)
                    self.channel_widget.ui.checkBox_whatsapp_consent.setChecked(wa_connected)
                    if not wa_allowed:
                        self.channel_widget.ui.label_whatsapp_status.setText("WhatsApp requires its own active $20 CAD/month plan.")
                    self.channel_widget.ui.radioButton_SMS.setEnabled(channel_allowed(account, "sms", user_id=self.user_id))
                    self.channel_widget.ui.radioButton_Email.setEnabled(channel_allowed(account, "email"))
                    self.channel_widget.ui.button_sms_connect.setEnabled(channel_allowed(account, "sms", user_id=self.user_id))
                    self.channel_widget.ui.button_sms_verify.setEnabled(channel_allowed(account, "sms", user_id=self.user_id))
                    from core.sms_enrollment import sms_user_for_phone
                    self.channel_widget.ui.button_sms_disconnect.setEnabled(
                        sms_user_for_phone(account.get("phone", ""), require_paid=False) == self.user_id
                    )
                    self.channel_widget.ui.checkBox_sms_consent.setChecked(
                        self.channel_widget.ui.button_sms_disconnect.isEnabled()
                    )
                    if not channel_allowed(account, "sms", user_id=self.user_id):
                        self.channel_widget.ui.label_sms_status.setText("SMS requires an active paid Discord + SMS plan. Trial accounts can use Email or Discord.")


                load_user_channel_data()

            # Connect Save/Cancel
            self.ui.buttonBox_save_cancel.accepted.connect(self._on_save_clicked)
            self.ui.buttonBox_save_cancel.rejected.connect(self.reject)
        except Exception as e:
            # Error handling for __init__ - log and re-raise since __init__ can't return None
            logger = get_component_logger("ui")
            logger.error(
                f"Failed to initialize ChannelManagementDialog: {e}", exc_info=True
            )
            raise

    @handle_errors(
        "handling save button click", default_return=None, user_friendly=True
    )
    def _on_save_clicked(self):
        """Wrapper to handle save button click and show error dialog if needed."""
        result = self.save_channel_settings()
        if result is False:
            # Error occurred (handled by decorator on save_channel_settings, but show user-friendly dialog)
            QMessageBox.critical(
                self,
                "Channel Settings Not Confirmed",
                "MHM could not confirm that all channel settings were saved. "
                "Some changes may already be saved. Your entries are still in this window. "
                "Check the selected channel and contact details, then save again. "
                "If this continues, ask your administrator to check the error log.",
            )

    @handle_errors("saving channel settings", default_return=False, user_friendly=True)
    def save_channel_settings(self):
        if not self.user_id:
            self.accept()
            return True

        prefs_result = get_user_data(self.user_id, "preferences")
        prefs = prefs_result.get("preferences") or {}
        user_data_result = get_user_data(self.user_id, "account")
        account = user_data_result.get("account") or {}
        channel, value = self.channel_widget.get_selected_channel()
        # Get timezone from channel widget
        timezone = self.channel_widget.get_timezone()
        # Get all contact info from widget
        contact_info = self.channel_widget.get_all_contact_info()

        from core.channel_access import channel_allowed
        if not channel_allowed(account, (channel or "").lower(), user_id=self.user_id):
            QMessageBox.warning(self, "Channel unavailable", "Email and Discord are available. SMS and WhatsApp each require their matching active paid plan.")
            return None

        # Collect validation errors
        validation_errors = []

        # Validate that the selected channel has valid contact info
        if channel == "Email" and not contact_info["email"]:
            validation_errors.append("Email address is required for Email service.")
        elif channel == "Discord" and not contact_info["discord_id"]:
            validation_errors.append("Discord ID is required for Discord service.")

        # Validate email if provided
        if contact_info["email"] and not is_valid_email(contact_info["email"]):
            validation_errors.append(f"Invalid email format: {contact_info['email']}")

        # Show validation errors if any
        if validation_errors:
            error_message = (
                "Please correct the following validation errors:\n\n"
                + "\n".join(validation_errors)
            )
            QMessageBox.warning(self, "Validation Errors", error_message)
            return None  # Validation already explains the problem; keep the draft open.

        if channel == "WhatsApp":
            from core.whatsapp_enrollment import connect_whatsapp, whatsapp_user_for_phone
            from communication.communication_channels.sms.phone import normalize_phone
            if not self.channel_widget.whatsapp_selection_valid():
                QMessageBox.warning(self, "Verify WhatsApp", "Verify WhatsApp ownership and consent before choosing WhatsApp.")
                return None
            phone = normalize_phone(contact_info["whatsapp_phone"])
            if whatsapp_user_for_phone(phone) != self.user_id:
                connect_whatsapp(self.user_id, phone, self.channel_widget.whatsapp_token,
                                 self.channel_widget.ui.checkBox_whatsapp_consent.isChecked(), self.user_id)
            account["whatsapp_phone"] = phone

        if channel == "SMS":
            from core.sms_enrollment import connect_sms, sms_user_for_phone
            from communication.communication_channels.sms.phone import normalize_phone
            if not self.channel_widget.sms_selection_valid():
                QMessageBox.warning(self, "Verify phone", "Verify phone ownership and consent before choosing SMS.")
                return None
            phone = normalize_phone(contact_info["phone"])
            if sms_user_for_phone(phone) != self.user_id:
                connect_sms(self.user_id, phone, self.channel_widget.sms_token,
                            self.channel_widget.ui.checkBox_sms_consent.isChecked(), self.user_id)
            account["phone"] = phone

        # Save channel type to preferences (lowercase for consistency)
        channel_type = channel.lower()
        # Ensure channel structure exists in preferences
        if "channel" not in prefs or not isinstance(prefs["channel"], dict):
            prefs["channel"] = {}
        prefs["channel"]["type"] = channel_type

        # Save the selected channel's contact info as chat_id
        chat_id = ""
        if channel == "Email":
            chat_id = contact_info["email"]
        elif channel == "WhatsApp":
            chat_id = account["whatsapp_phone"]
        elif channel == "SMS":
            chat_id = account["phone"]
        elif channel == "Discord":
            chat_id = contact_info["discord_id"]

        account["chat_id"] = chat_id

        if "settings" in prefs.get("channel", {}):
            del prefs["channel"]["settings"]
        # Remove any direct contact info from preferences
        for key in ["email", "phone", "discord_user_id"]:
            if key in prefs:
                del prefs[key]

        account["email"] = contact_info["email"] if contact_info["email"] else ""
        account["discord_user_id"] = (
            contact_info["discord_id"] if contact_info["discord_id"] else ""
        )

        account["timezone"] = timezone
        # Save both using the channel-specific function to avoid overwriting schedules
        if not update_channel_preferences(self.user_id, prefs):
            return False
        if not update_user_account(self.user_id, account):
            return False
        QMessageBox.information(self, "Success", "Channel settings saved successfully.")
        self.user_changed.emit()
        self.accept()
        return True

    @handle_errors("getting selected channel", default_return=(None, None))
    def get_selected_channel(self):
        return self.channel_widget.get_selected_channel()

    @handle_errors("setting selected channel", default_return=None)
    def set_selected_channel(self, channel, value):
        self.channel_widget.set_selected_channel(channel, value)
