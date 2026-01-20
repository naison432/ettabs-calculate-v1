import os
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QWidget,
    QVBoxLayout,
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon


class Header(QFrame):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(60)
        self.setObjectName("HeaderFrame")

        # Estilos visuales se definen en styles/style.qss usando #HeaderFrame

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)  # Margen izq/der
        layout.setSpacing(15)

        # --- 1. IZQUIERDA: Nombre del Proyecto ---
        self.project_name = QLabel("ETTABS Calculate")
        self.project_name.setStyleSheet(
            "font-size: 18px; font-weight: 700; color: #fff;"
        )
        layout.addWidget(self.project_name)

        layout.addStretch()  # Espaciador para empujar lo demás a la derecha

        # --- 2. DERECHA: Estados ---
        # Contenedor para los estados
        # --- 2. DERECHA: Estados ---
        # Contenedor para los estados
        status_container = QWidget()
        status_layout = QHBoxLayout(status_container)
        status_layout.setContentsMargins(0, 10, 0, 10)
        status_layout.setSpacing(12)

        # Estilo base para los badges
        self.badge_style_base = """
            QPushButton {
                border: 1px solid #334155;
                border-radius: 8px;
                padding: 4px 12px;
                font-size: 11px;
                font-weight: 600;
                text-align: left;
            }
        """

        # 1. Nombre del Archivo
        self.file_status = QPushButton("📄 Sin Archivo")
        self.file_status.setCursor(Qt.CursorShape.ArrowCursor)
        self.file_status.setStyleSheet(
            self.badge_style_base
            + "QPushButton { background-color: #1e293b; color: #94a3b8; }"
        )
        status_layout.addWidget(self.file_status)

        # 2. Conexión ETABS
        self.etabs_status = QPushButton(" Desconectado")
        self.etabs_status.setIcon(
            QIcon(os.path.join(os.getcwd(), "assets/icons/close-fill.svg"))
        )
        self.etabs_status.setIconSize(QSize(14, 14))
        self.etabs_status.setCursor(Qt.CursorShape.ArrowCursor)
        # Estado inicial descomectado
        self.etabs_status.setStyleSheet(
            self.badge_style_base
            + "QPushButton { background-color: #450a0a; color: #fca5a5; border: 1px solid #991b1b; }"
        )
        status_layout.addWidget(self.etabs_status)

        # 3. Estado de Análisis (Lock)
        self.lock_status = QPushButton("🔓 Model Unlocked")
        self.lock_status.setCursor(Qt.CursorShape.ArrowCursor)
        self.lock_status.setStyleSheet(
            self.badge_style_base
            + "QPushButton { background-color: #1e293b; color: #94a3b8; }"
        )
        status_layout.addWidget(self.lock_status)

        layout.addWidget(status_container)

        # --- WIDGETS ANTIGUOS (Comentados/Ocultos por ahora) ---
        # self._init_old_widgets(layout)

    def set_etabs_status(self, connected: bool):
        """Actualiza el indicador visual de conexión con ETABS."""
        if connected:
            self.etabs_status.setText(" Conectado")
            self.etabs_status.setIcon(
                QIcon(os.path.join(os.getcwd(), "assets/icons/check-line.svg"))
            )
            self.etabs_status.setStyleSheet(
                self.badge_style_base
                + "QPushButton { background-color: #064e3b; color: #6ee7b7; border: 1px solid #065f46; }"
            )
        else:
            self.etabs_status.setText(" Desconectado")
            self.etabs_status.setIcon(
                QIcon(os.path.join(os.getcwd(), "assets/icons/close-fill.svg"))
            )
            self.etabs_status.setStyleSheet(
                self.badge_style_base
                + "QPushButton { background-color: #450a0a; color: #fca5a5; border: 1px solid #991b1b; }"
            )

    def set_file_name(self, filename: str):
        """Actualiza el nombre del archivo mostrado."""
        if filename:
            self.file_status.setText(f"📄 {filename}")
            self.file_status.setStyleSheet(
                self.badge_style_base
                + "QPushButton { background-color: #1e293b; color: #e2e8f0; border: 1px solid #475569; }"
            )
        else:
            self.file_status.setText("📄 Sin Archivo")
            self.file_status.setStyleSheet(
                self.badge_style_base
                + "QPushButton { background-color: #1e293b; color: #94a3b8; }"
            )

    def set_lock_status(self, locked: bool):
        """Actualiza el estado de bloqueo/análisis."""
        if locked:
            self.lock_status.setText("🔒 Model Locked")
            self.lock_status.setStyleSheet(
                self.badge_style_base
                + "QPushButton { background-color: #431407; color: #fdba74; border: 1px solid #9a3412; }"
            )
        else:
            self.lock_status.setText("🔓 Model Unlocked")
            self.lock_status.setStyleSheet(
                self.badge_style_base
                + "QPushButton { background-color: #1e293b; color: #94a3b8; }"
            )

    def update_full_status(self, connected: bool, filename: str, locked: bool):
        """Actualiza todos los indicadores del header en una sola llamada."""
        self.set_etabs_status(connected)
        self.set_file_name(filename)
        self.set_lock_status(locked)
