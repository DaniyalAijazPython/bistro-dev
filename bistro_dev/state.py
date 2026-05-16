import reflex as rx


class AppState(rx.State):
    """Global application state."""

    # Navigation
    current_page: str = "home"
    menu_open: bool = False

    # Contact form
    contact_name: str = ""
    contact_email: str = ""
    contact_message: str = ""
    contact_submitted: bool = False
    contact_error: str = ""

    # Reservation form
    reservation_name: str = ""
    reservation_date: str = ""
    reservation_time: str = ""
    reservation_guests: str = "2"
    reservation_submitted: bool = False
    reservation_error: str = ""

    # Active menu category
    active_menu_category: str = "starters"

    # ── Navigation ─────────────────────────────────────────────────────────────
    def toggle_menu(self):
        self.menu_open = not self.menu_open

    def close_menu(self):
        self.menu_open = False

    # ── Menu ───────────────────────────────────────────────────────────────────
    def set_menu_category(self, category: str):
        self.active_menu_category = category

    # ── Contact setters ────────────────────────────────────────────────────────
    def set_contact_name(self, value: str):
        self.contact_name = value

    def set_contact_email(self, value: str):
        self.contact_email = value

    def set_contact_message(self, value: str):
        self.contact_message = value

    def submit_contact(self):
        if not self.contact_name or not self.contact_email or not self.contact_message:
            self.contact_error = "Please fill in all fields."
            return
        self.contact_submitted = True
        self.contact_error = ""
        self.contact_name = ""
        self.contact_email = ""
        self.contact_message = ""

    # ── Reservation setters ────────────────────────────────────────────────────
    def set_reservation_name(self, value: str):
        self.reservation_name = value

    def set_reservation_date(self, value: str):
        self.reservation_date = value

    def set_reservation_time(self, value: str):
        self.reservation_time = value

    def set_reservation_guests(self, value: str):
        self.reservation_guests = value

    def submit_reservation(self):
        if not self.reservation_name or not self.reservation_date or not self.reservation_time:
            self.reservation_error = "Please fill in all required fields."
            return
        self.reservation_submitted = True
        self.reservation_error = ""

    def reset_reservation(self):
        self.reservation_submitted = False
        self.reservation_name = ""
        self.reservation_date = ""
        self.reservation_time = ""
        self.reservation_guests = "2"
