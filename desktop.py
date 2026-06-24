
import os
import logging
from PySide6.QtWidgets import (
    QMainWindow, QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QGridLayout, QSplitter, QTreeWidget, QTreeWidgetItem,
    QStackedWidget, QTableWidget, QTableWidgetItem, QHeaderView,
    QMenuBar, QMenu, QToolBar, QStatusBar, QLabel, QPushButton,
    QLineEdit, QComboBox, QCheckBox, QGroupBox, QMessageBox,
    QFileDialog, QDialog, QDialogButtonBox, QSpinBox, QAbstractItemView,
    QSizePolicy, QDateEdit,
)
from PySide6.QtCore import Qt, QTimer, QSize, QDate
from PySide6.QtGui import QAction, QKeySequence, QFont, QColor, QIcon

from api_client import VApiClient

logger = logging.getLogger("vapi-desktop")

DARK_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #1e1e1e;
    color: #d4d4d4;
    font-family: "Segoe UI", sans-serif;
    font-size: 9pt;
}

QMenuBar {
    background-color: #2d2d2d;
    color: #d4d4d4;
    border-bottom: 1px solid #3c3c3c;
    padding: 1px 0px;
}
QMenuBar::item {
    padding: 4px 10px;
    background: transparent;
}
QMenuBar::item:selected {
    background-color: #094771;
}
QMenu {
    background-color: #252526;
    border: 1px solid #3c3c3c;
    color: #d4d4d4;
    padding: 4px 0px;
}
QMenu::item {
    padding: 5px 30px 5px 20px;
}
QMenu::item:selected {
    background-color: #094771;
}
QMenu::separator {
    height: 1px;
    background: #3c3c3c;
    margin: 4px 10px;
}

QToolBar {
    background-color: #2d2d2d;
    border-bottom: 1px solid #3c3c3c;
    spacing: 2px;
    padding: 2px 4px;
}
QToolBar::separator {
    width: 1px;
    background: #3c3c3c;
    margin: 4px 4px;
}
QToolButton {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 3px;
    padding: 3px 8px;
    color: #d4d4d4;
    font-size: 8pt;
}
QToolButton:hover {
    background-color: #3c3c3c;
    border-color: #505050;
}
QToolButton:pressed {
    background-color: #094771;
}

QStatusBar {
    background-color: #007acc;
    color: #ffffff;
    font-size: 8pt;
    border: none;
    min-height: 22px;
}
QStatusBar::item {
    border: none;
}
QStatusBar QLabel {
    color: #ffffff;
    padding: 0px 6px;
    font-size: 8pt;
}

QTreeWidget {
    background-color: #252526;
    border: none;
    color: #d4d4d4;
    font-size: 9pt;
    outline: none;
}
QTreeWidget::item {
    padding: 4px 6px;
    border: none;
}
QTreeWidget::item:selected {
    background-color: #094771;
    color: #ffffff;
}
QTreeWidget::item:hover:!selected {
    background-color: #2a2d2e;
}
QTreeWidget::branch {
    background-color: #252526;
}

QTableWidget {
    background-color: #1e1e1e;
    alternate-background-color: #232323;
    border: 1px solid #3c3c3c;
    gridline-color: #2d2d2d;
    color: #d4d4d4;
    font-size: 8pt;
    outline: none;
}
QTableWidget::item {
    padding: 2px 6px;
    border: none;
}
QTableWidget::item:selected {
    background-color: #264f78;
    color: #ffffff;
}
QHeaderView::section {
    background-color: #2d2d2d;
    color: #e0e0e0;
    border: none;
    border-right: 1px solid #3c3c3c;
    border-bottom: 1px solid #3c3c3c;
    padding: 4px 8px;
    font-size: 8pt;
    font-weight: bold;
}

QLineEdit, QSpinBox {
    background-color: #3c3c3c;
    border: 1px solid #505050;
    border-radius: 2px;
    padding: 4px 6px;
    color: #d4d4d4;
    font-size: 9pt;
    selection-background-color: #264f78;
}
QLineEdit:focus, QSpinBox:focus {
    border-color: #007acc;
}

QComboBox {
    background-color: #3c3c3c;
    border: 1px solid #505050;
    border-radius: 2px;
    padding: 4px 6px;
    color: #d4d4d4;
    font-size: 9pt;
    min-width: 100px;
}
QComboBox:hover {
    border-color: #007acc;
}
QComboBox::drop-down {
    border: none;
    width: 20px;
}
QComboBox QAbstractItemView {
    background-color: #252526;
    border: 1px solid #3c3c3c;
    color: #d4d4d4;
    selection-background-color: #094771;
}

QPushButton {
    background-color: #0e639c;
    border: none;
    border-radius: 2px;
    padding: 5px 14px;
    color: #ffffff;
    font-size: 9pt;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #1177bb;
}
QPushButton:pressed {
    background-color: #094771;
}
QPushButton:disabled {
    background-color: #3c3c3c;
    color: #808080;
}
QPushButton[cssClass="danger"] {
    background-color: #c72e2e;
}
QPushButton[cssClass="danger"]:hover {
    background-color: #d94444;
}
QPushButton[cssClass="secondary"] {
    background-color: #3c3c3c;
    color: #d4d4d4;
    border: 1px solid #505050;
}
QPushButton[cssClass="secondary"]:hover {
    background-color: #505050;
}

QGroupBox {
    background-color: #252526;
    border: 1px solid #3c3c3c;
    border-radius: 3px;
    margin-top: 12px;
    padding: 12px 8px 8px 8px;
    font-size: 9pt;
    font-weight: bold;
    color: #e0e0e0;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0px 6px;
}

QSplitter::handle {
    background-color: #3c3c3c;
    width: 1px;
}
QSplitter::handle:hover {
    background-color: #007acc;
}

QCheckBox {
    color: #d4d4d4;
    spacing: 6px;
}
QCheckBox::indicator {
    width: 14px;
    height: 14px;
    border: 1px solid #505050;
    border-radius: 2px;
    background-color: #3c3c3c;
}
QCheckBox::indicator:checked {
    background-color: #007acc;
    border-color: #007acc;
}

QScrollBar:vertical {
    background: #1e1e1e;
    width: 10px;
    border: none;
}
QScrollBar::handle:vertical {
    background: #424242;
    min-height: 20px;
    border-radius: 5px;
}
QScrollBar::handle:vertical:hover {
    background: #606060;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QScrollBar:horizontal {
    background: #1e1e1e;
    height: 10px;
    border: none;
}
QScrollBar::handle:horizontal {
    background: #424242;
    min-width: 20px;
    border-radius: 5px;
}
QScrollBar::handle:horizontal:hover {
    background: #606060;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

QDialog {
    background-color: #252526;
    color: #d4d4d4;
}

QDialogButtonBox QPushButton {
    min-width: 80px;
}
"""

_mono_font = None

def _get_mono_font():
    global _mono_font
    if _mono_font is None:
        _mono_font = QFont("Consolas", 9)
    return _mono_font


class DashboardPage(QWidget):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 6)
        layout.setSpacing(10)

        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #e0e0e0; padding-bottom: 2px;")
        layout.addWidget(title)

        stats_grid = QGridLayout()
        stats_grid.setSpacing(8)

        self.stat_providers = self._make_stat_box("Providers", "0")
        self.stat_keys = self._make_stat_box("Virtual Keys", "0")
        self.stat_today = self._make_stat_box("Requests Today", "0")
        self.stat_gateway = self._make_stat_box("Gateway", "Checking…")
        self.stat_total = self._make_stat_box("Total Requests", "0")
        self.stat_success = self._make_stat_box("Successful", "0")
        self.stat_failed = self._make_stat_box("Failed", "0")

        stats_grid.addWidget(self.stat_providers, 0, 0)
        stats_grid.addWidget(self.stat_keys, 0, 1)
        stats_grid.addWidget(self.stat_today, 0, 2)
        stats_grid.addWidget(self.stat_gateway, 0, 3)
        stats_grid.addWidget(self.stat_total, 1, 0)
        stats_grid.addWidget(self.stat_success, 1, 1)
        stats_grid.addWidget(self.stat_failed, 1, 2)

        layout.addLayout(stats_grid)

        group = QGroupBox("Recent Activity")
        group_layout = QVBoxLayout(group)
        group_layout.setContentsMargins(6, 16, 6, 6)

        self.activity_table = QTableWidget()
        self.activity_table.setColumnCount(5)
        self.activity_table.setHorizontalHeaderLabels(["Timestamp", "Virtual Key", "Method", "Endpoint", "Status"])
        self.activity_table.horizontalHeader().setStretchLastSection(True)
        self.activity_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.activity_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.activity_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.activity_table.verticalHeader().setVisible(False)
        self.activity_table.setAlternatingRowColors(True)
        self.activity_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.activity_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.activity_table.verticalHeader().setDefaultSectionSize(24)

        group_layout.addWidget(self.activity_table)
        layout.addWidget(group, 1)

    def _make_stat_box(self, label: str, value: str) -> QGroupBox:
        box = QGroupBox(label)
        box.setFixedHeight(80)
        vl = QVBoxLayout(box)
        vl.setContentsMargins(10, 18, 10, 6)
        val_label = QLabel(value)
        val_label.setObjectName("statValue")
        val_label.setStyleSheet("font-size: 20pt; font-weight: bold; color: #d4d4d4;")
        val_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        vl.addWidget(val_label)
        return box

    def _set_stat(self, box: QGroupBox, value: str, color: str = "#d4d4d4"):
        lbl = box.findChild(QLabel, "statValue")
        if lbl:
            lbl.setText(str(value))
            lbl.setStyleSheet(f"font-size: 20pt; font-weight: bold; color: {color};")

    def refresh(self):
        stats = self.client.get_usage_stats()
        self._set_stat(self.stat_providers, str(stats["providers_count"]))
        self._set_stat(self.stat_keys, str(stats["keys_count"]))
        self._set_stat(self.stat_today, str(stats["requests_today"]))
        self._set_stat(self.stat_total, str(stats["total_requests"]))
        self._set_stat(self.stat_success, str(stats["success_requests"]), "#608b4e")
        self._set_stat(self.stat_failed, str(stats["failed_requests"]), "#ce4844")

        is_online = self.client.check_gateway_health()
        self._set_stat(
            self.stat_gateway,
            "Online" if is_online else "Offline",
            "#608b4e" if is_online else "#ce4844",
        )

        logs = self.client.get_logs(limit=15)
        self.activity_table.setRowCount(len(logs))
        for i, log in enumerate(logs):
            self.activity_table.setItem(i, 0, QTableWidgetItem(log["timestamp"]))
            self.activity_table.setItem(i, 1, QTableWidgetItem(log["virtual_key_name"]))

            method_item = QTableWidgetItem(log["method"])
            method_item.setForeground(QColor("#569cd6"))
            self.activity_table.setItem(i, 2, method_item)

            ep_item = QTableWidgetItem(log["endpoint"])
            ep_item.setFont(_get_mono_font())
            self.activity_table.setItem(i, 3, ep_item)

            status_item = QTableWidgetItem(str(log["status_code"]))
            status_item.setTextAlignment(Qt.AlignCenter)
            sc = log["status_code"]
            if 200 <= sc < 300:
                status_item.setForeground(QColor("#608b4e"))
            elif sc >= 400:
                status_item.setForeground(QColor("#ce4844"))
            self.activity_table.setItem(i, 4, status_item)

class ProvidersPage(QWidget):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 6)
        layout.setSpacing(10)

        title = QLabel("Providers")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #e0e0e0;")
        layout.addWidget(title)

        form_box = QGroupBox("Add / Update Provider")
        form_layout = QHBoxLayout(form_box)
        form_layout.setContentsMargins(10, 20, 10, 10)
        form_layout.setSpacing(8)

        self.provider_combo = QComboBox()
        self.provider_combo.addItems(["Gemini", "OpenAI"])
        self.provider_combo.setMinimumWidth(120)

        self.api_key_input = QLineEdit()
        self.api_key_input.setPlaceholderText("Enter real provider API key…")
        self.api_key_input.setEchoMode(QLineEdit.Password)

        save_btn = QPushButton("Save Key")
        save_btn.clicked.connect(self._on_save)

        form_layout.addWidget(QLabel("Provider:"))
        form_layout.addWidget(self.provider_combo)
        form_layout.addWidget(QLabel("API Key:"))
        form_layout.addWidget(self.api_key_input, 1)
        form_layout.addWidget(save_btn)

        layout.addWidget(form_box)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Status", "Created", "Actions"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.verticalHeader().setDefaultSectionSize(28)

        layout.addWidget(self.table, 1)

    def _on_save(self):
        name = self.provider_combo.currentText()
        key = self.api_key_input.text().strip()
        if not key:
            QMessageBox.warning(self, "vAPI", "API Key cannot be empty.")
            return
        ok = self.client.save_provider(name, key)
        if ok:
            self.api_key_input.clear()
            self.refresh()
            mw = self.window()
            if isinstance(mw, MainWindow):
                mw.refresh_status_bar()
        else:
            QMessageBox.critical(self, "vAPI", "Failed to save provider.")

    def refresh(self):
        providers = self.client.get_providers()
        self.table.setRowCount(len(providers))
        for i, p in enumerate(providers):
            self.table.setItem(i, 0, QTableWidgetItem(str(p["id"])))
            self.table.setItem(i, 1, QTableWidgetItem(p["name"]))

            status_item = QTableWidgetItem("Active" if p["is_active"] else "Inactive")
            status_item.setForeground(QColor("#608b4e") if p["is_active"] else QColor("#ce4844"))
            self.table.setItem(i, 2, status_item)

            self.table.setItem(i, 3, QTableWidgetItem(p["created_at"]))

            actions = QWidget()
            al = QHBoxLayout(actions)
            al.setContentsMargins(4, 2, 4, 2)
            al.setSpacing(4)

            test_btn = QPushButton("Test")
            test_btn.setProperty("cssClass", "secondary")
            test_btn.setFixedHeight(22)
            test_btn.setStyleSheet(test_btn.styleSheet())
            pid = p["id"]
            test_btn.clicked.connect(lambda checked, _id=pid: self._on_test(_id))

            del_btn = QPushButton("Delete")
            del_btn.setProperty("cssClass", "danger")
            del_btn.setFixedHeight(22)
            del_btn.setStyleSheet(del_btn.styleSheet())
            del_btn.clicked.connect(lambda checked, _id=pid: self._on_delete(_id))

            al.addWidget(test_btn)
            al.addWidget(del_btn)
            al.addStretch()
            self.table.setCellWidget(i, 4, actions)

    def _on_test(self, provider_id: int):
        ok, msg = self.client.test_provider_connection(provider_id)
        if ok:
            QMessageBox.information(self, "Connection Test", f"Status: Connected\n{msg}")
        else:
            QMessageBox.warning(self, "Connection Test", f"Status: Failed\n{msg}")

    def _on_delete(self, provider_id: int):
        reply = QMessageBox.question(
            self, "Confirm Delete",
            "Delete this provider and all its virtual keys?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.client.delete_provider(provider_id)
            self.refresh()
            mw = self.window()
            if isinstance(mw, MainWindow):
                mw.refresh_all()

class VirtualKeysPage(QWidget):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 6)
        layout.setSpacing(10)

        title = QLabel("Virtual Keys")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #e0e0e0;")
        layout.addWidget(title)

        form_box = QGroupBox("Create New Virtual Key")
        form_layout = QHBoxLayout(form_box)
        form_layout.setContentsMargins(10, 20, 10, 10)
        form_layout.setSpacing(8)

        self.provider_combo = QComboBox()
        self.provider_combo.setMinimumWidth(120)

        self.key_name_input = QLineEdit()
        self.key_name_input.setPlaceholderText("Key name (e.g. dev-chatbot)")

        self.allowed_models_input = QLineEdit()
        self.allowed_models_input.setPlaceholderText("Allowed models (comma separated)")

        gen_btn = QPushButton("Generate Key")
        gen_btn.clicked.connect(self._on_generate)

        form_layout.addWidget(QLabel("Provider:"))
        form_layout.addWidget(self.provider_combo)
        form_layout.addWidget(QLabel("Name:"))
        form_layout.addWidget(self.key_name_input)
        form_layout.addWidget(QLabel("Models:"))
        form_layout.addWidget(self.allowed_models_input, 1)
        form_layout.addWidget(gen_btn)

        layout.addWidget(form_box)

        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Provider", "Key", "Status", "Budget", "Models", "Actions"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(6, QHeaderView.ResizeToContents)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.verticalHeader().setDefaultSectionSize(28)

        layout.addWidget(self.table, 1)

    def _on_generate(self):
        name = self.key_name_input.text().strip()
        if not name:
            QMessageBox.warning(self, "vAPI", "Key name cannot be empty.")
            return
        if self.provider_combo.count() == 0:
            QMessageBox.warning(self, "vAPI", "No providers configured. Add a provider first.")
            return

        models_text = self.allowed_models_input.text().strip()
        models_json = ""
        if models_text:
            import json
            models_list = [m.strip() for m in models_text.split(",") if m.strip()]
            models_json = json.dumps(models_list)

        pid = self.provider_combo.currentData()
        token = self.client.create_virtual_key(name, pid, models_json)
        if token:
            self.key_name_input.clear()
            self.allowed_models_input.clear()
            self.refresh()
            QMessageBox.information(
                self, "Virtual Key Created",
                f"Key generated successfully.\n\n{token}\n\nThis key has been copied to clipboard.",
            )
            QApplication.clipboard().setText(token)
            mw = self.window()
            if isinstance(mw, MainWindow):
                mw.refresh_status_bar()
        else:
            QMessageBox.critical(self, "vAPI", "Failed to create virtual key.")

    def _populate_provider_combo(self):
        self.provider_combo.clear()
        providers = self.client.get_providers()
        for p in providers:
            self.provider_combo.addItem(p["name"], p["id"])

    def refresh(self):
        self._populate_provider_combo()
        keys = self.client.get_virtual_keys()
        self.table.setRowCount(len(keys))
        for i, vk in enumerate(keys):
            self.table.setItem(i, 0, QTableWidgetItem(str(vk["id"])))
            self.table.setItem(i, 1, QTableWidgetItem(vk["name"]))
            self.table.setItem(i, 2, QTableWidgetItem(vk["provider_name"]))

            key_item = QTableWidgetItem(vk["key"])
            key_item.setFont(_get_mono_font())
            self.table.setItem(i, 3, key_item)

            status_item = QTableWidgetItem("Active" if vk["is_active"] else "Disabled")
            status_item.setForeground(QColor("#608b4e") if vk["is_active"] else QColor("#ce4844"))
            self.table.setItem(i, 4, status_item)

            budget_parts = []
            if vk["daily_budget"] is not None:
                budget_parts.append(f"D:{vk['daily_budget']}")
            if vk["monthly_budget"] is not None:
                budget_parts.append(f"M:{vk['monthly_budget']}")
            self.table.setItem(i, 5, QTableWidgetItem(" ".join(budget_parts) if budget_parts else "—"))

            self.table.setItem(i, 6, QTableWidgetItem(vk["allowed_models"] if vk["allowed_models"] else "—"))

            actions = QWidget()
            al = QHBoxLayout(actions)
            al.setContentsMargins(2, 2, 2, 2)
            al.setSpacing(3)

            vk_id = vk["id"]
            vk_key = vk["key"]
            is_active = vk["is_active"]

            copy_btn = QPushButton("Copy")
            copy_btn.setProperty("cssClass", "secondary")
            copy_btn.setFixedHeight(22)
            copy_btn.setStyleSheet(copy_btn.styleSheet())
            copy_btn.clicked.connect(lambda checked, k=vk_key: QApplication.clipboard().setText(k))

            toggle_text = "Disable" if is_active else "Enable"
            toggle_btn = QPushButton(toggle_text)
            toggle_btn.setProperty("cssClass", "secondary")
            toggle_btn.setFixedHeight(22)
            toggle_btn.setStyleSheet(toggle_btn.styleSheet())
            toggle_btn.clicked.connect(
                lambda checked, _id=vk_id, _active=is_active: self._on_toggle(_id, not _active)
            )

            regen_btn = QPushButton("Rotate")
            regen_btn.setProperty("cssClass", "secondary")
            regen_btn.setFixedHeight(22)
            regen_btn.setStyleSheet(regen_btn.styleSheet())
            regen_btn.clicked.connect(lambda checked, _id=vk_id: self._on_regenerate(_id))

            revoke_btn = QPushButton("Revoke")
            revoke_btn.setProperty("cssClass", "danger")
            revoke_btn.setFixedHeight(22)
            revoke_btn.setStyleSheet(revoke_btn.styleSheet())
            revoke_btn.clicked.connect(lambda checked, _id=vk_id: self._on_revoke(_id))

            al.addWidget(copy_btn)
            al.addWidget(toggle_btn)
            al.addWidget(regen_btn)
            al.addWidget(revoke_btn)
            al.addStretch()
            self.table.setCellWidget(i, 7, actions)

    def _on_toggle(self, vk_id: int, new_state: bool):
        self.client.toggle_virtual_key(vk_id, new_state)
        self.refresh()

    def _on_regenerate(self, vk_id: int):
        reply = QMessageBox.question(
            self, "Rotate Key",
            "This will invalidate the current key token. Continue?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            new_token = self.client.regenerate_virtual_key(vk_id)
            if new_token:
                QApplication.clipboard().setText(new_token)
                QMessageBox.information(
                    self, "Key Rotated",
                    f"New token (copied to clipboard):\n\n{new_token}",
                )
                self.refresh()

    def _on_revoke(self, vk_id: int):
        reply = QMessageBox.question(
            self, "Revoke Key",
            "Permanently delete this virtual key? This cannot be undone.",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.client.revoke_virtual_key(vk_id)
            self.refresh()
            mw = self.window()
            if isinstance(mw, MainWindow):
                mw.refresh_status_bar()

class LogsPage(QWidget):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 6)
        layout.setSpacing(10)

        header_row = QHBoxLayout()
        title = QLabel("Usage Logs")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #e0e0e0;")
        header_row.addWidget(title)
        header_row.addStretch()

        refresh_btn = QPushButton("Refresh")
        refresh_btn.setProperty("cssClass", "secondary")
        refresh_btn.setStyleSheet(refresh_btn.styleSheet())
        refresh_btn.clicked.connect(self.refresh)
        header_row.addWidget(refresh_btn)

        layout.addLayout(header_row)

        filter_box = QGroupBox("Filters")
        filter_layout = QHBoxLayout(filter_box)
        filter_layout.setContentsMargins(10, 20, 10, 10)
        filter_layout.setSpacing(8)
        
        self.prov_filter = QComboBox()
        self.key_filter = QComboBox()
        
        self.status_filter = QComboBox()
        self.status_filter.addItems(["Any Status", "Success (2xx)", "Error (4xx/5xx)", "429", "502", "503"])
        
        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDisplayFormat("yyyy-MM-dd")
        self.start_date.setDate(QDate.currentDate().addDays(-7))
        
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDisplayFormat("yyyy-MM-dd")
        self.end_date.setDate(QDate.currentDate().addDays(1))
        
        self.use_date_filter = QCheckBox("Date:")
        self.use_date_filter.setChecked(False)
        
        apply_btn = QPushButton("Apply")
        apply_btn.clicked.connect(self.refresh)
        
        filter_layout.addWidget(self.prov_filter)
        filter_layout.addWidget(self.key_filter)
        filter_layout.addWidget(self.status_filter)
        filter_layout.addWidget(self.use_date_filter)
        filter_layout.addWidget(self.start_date)
        filter_layout.addWidget(QLabel("-"))
        filter_layout.addWidget(self.end_date)
        filter_layout.addWidget(apply_btn)
        filter_layout.addStretch()
        
        layout.addWidget(filter_box)

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "Timestamp", "Virtual Key", "Method", "Endpoint", "Status", "Cost", "ID"
        ])
        self.table.horizontalHeader().setStretchLastSection(False)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Interactive)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(6, QHeaderView.ResizeToContents)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.verticalHeader().setDefaultSectionSize(24)
        self.table.setSortingEnabled(True)

        layout.addWidget(self.table, 1)

    def _populate_filters(self):
        providers = self.client.get_providers()
        
        cur_prov = self.prov_filter.currentData()
        cur_key = self.key_filter.currentData()
        
        self.prov_filter.blockSignals(True)
        self.prov_filter.clear()
        self.prov_filter.addItem("Any Provider", None)
        for p in providers:
            self.prov_filter.addItem(p["name"], p["id"])
        idx = self.prov_filter.findData(cur_prov)
        if idx >= 0: self.prov_filter.setCurrentIndex(idx)
        self.prov_filter.blockSignals(False)

        self.key_filter.blockSignals(True)
        self.key_filter.clear()
        self.key_filter.addItem("Any Virtual Key", None)
        keys = self.client.get_virtual_keys()
        for k in keys:
            self.key_filter.addItem(k["name"], k["id"])
        idx = self.key_filter.findData(cur_key)
        if idx >= 0: self.key_filter.setCurrentIndex(idx)
        self.key_filter.blockSignals(False)

    def refresh(self):
        self._populate_filters()
        
        kwargs = {}
        if self.use_date_filter.isChecked():
            kwargs["start_date"] = self.start_date.date().toString("yyyy-MM-dd") + " 00:00:00"
            kwargs["end_date"] = self.end_date.date().toString("yyyy-MM-dd") + " 23:59:59"
            
        pid = self.prov_filter.currentData()
        if pid: kwargs["provider_id"] = pid
        
        kid = self.key_filter.currentData()
        if kid: kwargs["virtual_key_id"] = kid
        
        status = self.status_filter.currentText()
        if status != "Any Status":
            kwargs["status_code"] = status
            
        self.table.setSortingEnabled(False)
        logs = self.client.get_logs(limit=200, **kwargs)
        self.table.setRowCount(len(logs))
        for i, log in enumerate(logs):
            self.table.setItem(i, 0, QTableWidgetItem(log["timestamp"]))
            self.table.setItem(i, 1, QTableWidgetItem(log["virtual_key_name"]))

            method_item = QTableWidgetItem(log["method"])
            method_item.setForeground(QColor("#569cd6"))
            self.table.setItem(i, 2, method_item)

            ep_item = QTableWidgetItem(log["endpoint"])
            ep_item.setFont(_get_mono_font())
            self.table.setItem(i, 3, ep_item)

            status_item = QTableWidgetItem(str(log["status_code"]))
            status_item.setTextAlignment(Qt.AlignCenter)
            sc = log["status_code"]
            if 200 <= sc < 300:
                status_item.setForeground(QColor("#608b4e"))
            elif sc >= 400:
                status_item.setForeground(QColor("#ce4844"))
            self.table.setItem(i, 4, status_item)

            cost_item = QTableWidgetItem(f"{log['cost']:.1f}")
            cost_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(i, 5, cost_item)

            self.table.setItem(i, 6, QTableWidgetItem(str(log["id"])))

        self.table.setSortingEnabled(True)

class SettingsPage(QWidget):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 6)
        layout.setSpacing(10)

        title = QLabel("Settings")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #e0e0e0;")
        layout.addWidget(title)

        form_box = QGroupBox("Configuration")
        form = QFormLayout(form_box)
        form.setContentsMargins(12, 20, 12, 12)
        form.setSpacing(10)

        self.port_input = QSpinBox()
        self.port_input.setRange(1024, 65535)
        self.port_input.setValue(8000)
        form.addRow("Gateway Port:", self.port_input)

        self.db_label = QLabel(os.path.abspath("vapi.db"))
        self.db_label.setFont(_get_mono_font())
        self.db_label.setStyleSheet("color: #808080;")
        form.addRow("Database:", self.db_label)

        self.auto_start_cb = QCheckBox("Start gateway automatically on launch")
        self.auto_start_cb.setChecked(True)
        form.addRow("Auto Start:", self.auto_start_cb)

        layout.addWidget(form_box)

        ei_box = QGroupBox("Data Management")
        ei_layout = QHBoxLayout(ei_box)
        ei_layout.setContentsMargins(12, 20, 12, 12)
        ei_layout.setSpacing(8)

        export_btn = QPushButton("Export Configuration…")
        export_btn.clicked.connect(self._on_export)
        import_btn = QPushButton("Import Configuration…")
        import_btn.setProperty("cssClass", "secondary")
        import_btn.setStyleSheet(import_btn.styleSheet())
        import_btn.clicked.connect(self._on_import)

        ei_layout.addWidget(export_btn)
        ei_layout.addWidget(import_btn)
        ei_layout.addStretch()

        layout.addWidget(ei_box)
        layout.addStretch()

    def _on_export(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Export Configuration", "vapi-export.json", "JSON Files (*.json)"
        )
        if path:
            ok = self.client.export_config(path)
            if ok:
                QMessageBox.information(self, "Export", f"Configuration exported to:\n{path}")
            else:
                QMessageBox.critical(self, "Export", "Export failed.")

    def _on_import(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Import Configuration", "", "JSON Files (*.json)"
        )
        if path:
            reply = QMessageBox.question(
                self, "Confirm Import",
                "This will merge imported data with the current database. Continue?",
                QMessageBox.Yes | QMessageBox.No,
            )
            if reply == QMessageBox.Yes:
                ok = self.client.import_config(path)
                if ok:
                    QMessageBox.information(self, "Import", "Configuration imported successfully.")
                    mw = self.window()
                    if isinstance(mw, MainWindow):
                        mw.refresh_all()
                else:
                    QMessageBox.critical(self, "Import", "Import failed.")

    def refresh(self):
        port = self.client.get_setting("gateway_port", "8000")
        try:
            self.port_input.setValue(int(port))
        except ValueError:
            pass

    def save_settings(self):
        self.client.save_setting("gateway_port", str(self.port_input.value()))

class DiagnosticsPage(QWidget):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 6)
        layout.setSpacing(10)

        title = QLabel("Gateway Diagnostics")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #e0e0e0;")
        layout.addWidget(title)
        
        subtitle = QLabel("Note: Provider API tests check for network reachability (DNS, Firewalls, Internet) to ensure your connection is unblocked. They do not test API key authentication.")
        subtitle.setStyleSheet("color: #aaaaaa; font-size: 9pt; font-style: italic;")
        subtitle.setWordWrap(True)
        layout.addWidget(subtitle)
        
        self.run_btn = QPushButton("Run Full Diagnostics")
        self.run_btn.clicked.connect(self._on_run)
        self.run_btn.setProperty("cssClass", "primary")
        layout.addWidget(self.run_btn, alignment=Qt.AlignLeft)

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Status", "Component", "Latency"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.verticalHeader().setDefaultSectionSize(28)

        layout.addWidget(self.table, 1)
        
        self._populate_initial()

    def _populate_initial(self):
        components = ["Database", "Encryption", "Internet Access", "Gemini Reachability", "OpenAI Reachability", "Gateway Thread"]
        self.table.setRowCount(len(components))
        for i, comp in enumerate(components):
            self.table.setItem(i, 0, QTableWidgetItem("⚪"))
            self.table.setItem(i, 1, QTableWidgetItem(comp))
            self.table.setItem(i, 2, QTableWidgetItem("Pending"))

    def _on_run(self):
        self.run_btn.setEnabled(False)
        self.run_btn.setText("Running...")
        QApplication.processEvents()
        
        results = self.client.run_diagnostics()
        
        self.table.setRowCount(len(results))
        for i, res in enumerate(results):
            self.table.setItem(i, 0, QTableWidgetItem(res["status"]))
            self.table.setItem(i, 1, QTableWidgetItem(res["name"]))
            self.table.setItem(i, 2, QTableWidgetItem(res["latency"]))
            
        self.run_btn.setEnabled(True)
        self.run_btn.setText("Run Full Diagnostics")

    def refresh(self):
        pass

class MainWindow(QMainWindow):

    def __init__(self, client: VApiClient, parent=None):
        super().__init__(parent)
        self.client = client
        self.setWindowTitle("vAPI — Virtual API Gateway")
        self.resize(1100, 720)
        self.setMinimumSize(800, 500)
        
        # Load the logo dynamically
        icon_path = None
        if os.path.exists("logo.png"):
            icon_path = "logo.png"
        elif os.path.exists("logo.ico"):
            icon_path = "logo.ico"
            
        if icon_path:
            self.setWindowIcon(QIcon(icon_path))

        self._build_menu_bar()
        self._build_toolbar()
        self._build_central()
        self._build_status_bar()

        self._refresh_timer = QTimer(self)
        self._refresh_timer.timeout.connect(self._on_auto_refresh)
        self._refresh_timer.start(15000)

        QTimer.singleShot(100, self.refresh_all)

    def _build_menu_bar(self):
        mb = self.menuBar()

        file_menu = mb.addMenu("&File")

        export_act = QAction("&Export Configuration…", self)
        export_act.setShortcut(QKeySequence("Ctrl+E"))
        export_act.triggered.connect(self._on_export)
        file_menu.addAction(export_act)

        import_act = QAction("&Import Configuration…", self)
        import_act.setShortcut(QKeySequence("Ctrl+I"))
        import_act.triggered.connect(self._on_import)
        file_menu.addAction(import_act)

        file_menu.addSeparator()

        quit_act = QAction("E&xit", self)
        quit_act.setShortcut(QKeySequence("Ctrl+Q"))
        quit_act.triggered.connect(self.close)
        file_menu.addAction(quit_act)

        edit_menu = mb.addMenu("&Edit")

        copy_act = QAction("&Copy Selected Key", self)
        copy_act.setShortcut(QKeySequence("Ctrl+C"))
        copy_act.triggered.connect(self._on_copy_key)
        edit_menu.addAction(copy_act)

        refresh_act = QAction("&Refresh All", self)
        refresh_act.setShortcut(QKeySequence("F5"))
        refresh_act.triggered.connect(self.refresh_all)
        edit_menu.addAction(refresh_act)

        view_menu = mb.addMenu("&View")

        self._toolbar_toggle = QAction("&Toolbar", self)
        self._toolbar_toggle.setCheckable(True)
        self._toolbar_toggle.setChecked(True)
        self._toolbar_toggle.triggered.connect(lambda c: self._toolbar.setVisible(c))
        view_menu.addAction(self._toolbar_toggle)

        self._statusbar_toggle = QAction("&Status Bar", self)
        self._statusbar_toggle.setCheckable(True)
        self._statusbar_toggle.setChecked(True)
        self._statusbar_toggle.triggered.connect(lambda c: self.statusBar().setVisible(c))
        view_menu.addAction(self._statusbar_toggle)

        gw_menu = mb.addMenu("&Gateway")

        self._start_gw_act = QAction("Start &Gateway", self)
        self._start_gw_act.setEnabled(False)
        gw_menu.addAction(self._start_gw_act)

        self._stop_gw_act = QAction("Sto&p Gateway", self)
        self._stop_gw_act.setEnabled(False)
        gw_menu.addAction(self._stop_gw_act)

        tools_menu = mb.addMenu("&Tools")
        settings_act = QAction("&Settings", self)
        settings_act.triggered.connect(lambda: self._navigate_to(4))
        tools_menu.addAction(settings_act)

        help_menu = mb.addMenu("&Help")
        about_act = QAction("&About vAPI", self)
        about_act.triggered.connect(self._on_about)
        help_menu.addAction(about_act)

    def _build_toolbar(self):
        self._toolbar = QToolBar("Main Toolbar")
        self._toolbar.setMovable(False)
        self._toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(self._toolbar)

        new_prov = QAction("New Provider", self)
        new_prov.setShortcut(QKeySequence("Ctrl+Shift+P"))
        new_prov.triggered.connect(lambda: self._navigate_to(1))
        self._toolbar.addAction(new_prov)

        new_key = QAction("New Virtual Key", self)
        new_key.setShortcut(QKeySequence("Ctrl+N"))
        new_key.triggered.connect(lambda: self._navigate_to(2))
        self._toolbar.addAction(new_key)

        copy_key = QAction("Copy Key", self)
        copy_key.triggered.connect(self._on_copy_key)
        self._toolbar.addAction(copy_key)

        self._toolbar.addSeparator()

        refresh = QAction("Refresh", self)
        refresh.setShortcut(QKeySequence("Ctrl+R"))
        refresh.triggered.connect(self.refresh_all)
        self._toolbar.addAction(refresh)

        self._toolbar.addSeparator()

        self._gw_status_label = QLabel("  Gateway: Checking…  ")
        self._gw_status_label.setStyleSheet("color: #cccccc; font-size: 8pt;")
        self._toolbar.addWidget(self._gw_status_label)

    def _build_central(self):
        splitter = QSplitter(Qt.Horizontal)
        splitter.setHandleWidth(1)

        self._nav_tree = QTreeWidget()
        self._nav_tree.setHeaderHidden(True)
        self._nav_tree.setRootIsDecorated(False)
        self._nav_tree.setIndentation(16)
        self._nav_tree.setMinimumWidth(140)
        self._nav_tree.setMaximumWidth(260)

        items = ["Dashboard", "Providers", "Virtual Keys", "Usage Logs", "Settings", "Diagnostics"]
        for label in items:
            item = QTreeWidgetItem([label])
            self._nav_tree.addTopLevelItem(item)

        self._nav_tree.setCurrentItem(self._nav_tree.topLevelItem(0))
        self._nav_tree.currentItemChanged.connect(self._on_nav_changed)

        self._pages = QStackedWidget()

        self._dashboard_page = DashboardPage(self.client)
        self._providers_page = ProvidersPage(self.client)
        self._keys_page = VirtualKeysPage(self.client)
        self._logs_page = LogsPage(self.client)
        self._settings_page = SettingsPage(self.client)
        self._diagnostics_page = DiagnosticsPage(self.client)

        self._pages.addWidget(self._dashboard_page)
        self._pages.addWidget(self._providers_page)
        self._pages.addWidget(self._keys_page)
        self._pages.addWidget(self._logs_page)
        self._pages.addWidget(self._settings_page)
        self._pages.addWidget(self._diagnostics_page)

        splitter.addWidget(self._nav_tree)
        splitter.addWidget(self._pages)
        splitter.setStretchFactor(0, 0)
        splitter.setStretchFactor(1, 1)
        splitter.setSizes([180, 920])

        self.setCentralWidget(splitter)

    def _build_status_bar(self):
        sb = self.statusBar()

        self._sb_gateway = QLabel("Gateway: Checking…")
        self._sb_db = QLabel(f"DB: {os.path.abspath('vapi.db')}")
        self._sb_providers = QLabel("Providers: 0")
        self._sb_keys = QLabel("Keys: 0")
        self._sb_port = QLabel("Port: 8000")

        sb.addWidget(self._sb_gateway)
        sb.addWidget(self._make_sb_sep())
        sb.addWidget(self._sb_db)
        sb.addWidget(self._make_sb_sep())
        sb.addPermanentWidget(self._sb_providers)
        sb.addPermanentWidget(self._make_sb_sep())
        sb.addPermanentWidget(self._sb_keys)
        sb.addPermanentWidget(self._make_sb_sep())
        sb.addPermanentWidget(self._sb_port)

    def _make_sb_sep(self):
        sep = QLabel("|")
        sep.setStyleSheet("color: rgba(255,255,255,0.3); padding: 0 2px;")
        return sep

    def _on_nav_changed(self, current, previous):
        if current:
            idx = self._nav_tree.indexOfTopLevelItem(current)
            if idx >= 0:
                self._pages.setCurrentIndex(idx)
                self._refresh_current_page(idx)

    def _navigate_to(self, idx: int):
        self._nav_tree.setCurrentItem(self._nav_tree.topLevelItem(idx))

    def refresh_all(self):
        self._dashboard_page.refresh()
        self._providers_page.refresh()
        self._keys_page.refresh()
        self._logs_page.refresh()
        self._settings_page.refresh()
        self.refresh_status_bar()

    def _refresh_current_page(self, idx: int):
        pages = [
            self._dashboard_page,
            self._providers_page,
            self._keys_page,
            self._logs_page,
            self._settings_page,
        ]
        if 0 <= idx < len(pages):
            pages[idx].refresh()

    def refresh_status_bar(self):
        stats = self.client.get_usage_stats()
        self._sb_providers.setText(f"Providers: {stats['providers_count']}")
        self._sb_keys.setText(f"Keys: {stats['keys_count']}")

        is_online = self.client.check_gateway_health()
        gw_text = "Gateway: Online" if is_online else "Gateway: Offline"
        self._sb_gateway.setText(gw_text)
        self._gw_status_label.setText(f"  {gw_text}  ")
        if is_online:
            self._gw_status_label.setStyleSheet("color: #608b4e; font-size: 8pt; font-weight: bold;")
        else:
            self._gw_status_label.setStyleSheet("color: #ce4844; font-size: 8pt; font-weight: bold;")

    def _on_auto_refresh(self):
        self.refresh_status_bar()
        if self._pages.currentIndex() == 0:
            self._dashboard_page.refresh()

    def _on_copy_key(self):
        if self._pages.currentIndex() == 2:
            table = self._keys_page.table
            row = table.currentRow()
            if row >= 0:
                key_item = table.item(row, 3)
                if key_item:
                    QApplication.clipboard().setText(key_item.text())
                    self.statusBar().showMessage("Key copied to clipboard.", 3000)
                    return
        self.statusBar().showMessage("No key selected. Navigate to Virtual Keys and select a row.", 3000)

    def _on_export(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Export Configuration", "vapi-export.json", "JSON Files (*.json)"
        )
        if path:
            ok = self.client.export_config(path)
            if ok:
                QMessageBox.information(self, "Export", f"Configuration exported to:\n{path}")
            else:
                QMessageBox.critical(self, "Export", "Export failed.")

    def _on_import(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Import Configuration", "", "JSON Files (*.json)"
        )
        if path:
            reply = QMessageBox.question(
                self, "Confirm Import",
                "This will merge imported data with the current database. Continue?",
                QMessageBox.Yes | QMessageBox.No,
            )
            if reply == QMessageBox.Yes:
                ok = self.client.import_config(path)
                if ok:
                    QMessageBox.information(self, "Import", "Configuration imported successfully.")
                    self.refresh_all()
                else:
                    QMessageBox.critical(self, "Import", "Import failed.")

    def _on_about(self):
        QMessageBox.about(
            self,
            "About vAPI",
            "<h3>vAPI — Virtual API Gateway</h3>"
            "<p>Local-first API key management and proxy gateway.</p>"
            "<p>Store real provider keys securely. Generate unlimited virtual keys. "
            "Forward requests transparently.</p>"
            "<p style='color:#808080;'>Built with PySide6 + FastAPI + SQLite</p>",
        )
