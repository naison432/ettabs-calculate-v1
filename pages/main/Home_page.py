from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QScrollArea,
    QGridLayout,
    QGroupBox,
    QFrame,
    QHBoxLayout,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        # 1. Layout Principal (Scrollable)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("background-color: transparent;")

        # Contenedor del contenido escrolleable
        content_widget = QWidget()
        scroll_layout = QVBoxLayout(content_widget)
        scroll_layout.setSpacing(20)
        scroll_layout.setContentsMargins(30, 30, 30, 30)

        # --- SECCIONES ---

        # 1. Encabezado
        self._add_header_section(scroll_layout)

        # 2. Información General
        self._add_general_info_section(scroll_layout)

        # 3. Geometría Global
        self._add_geometry_section(scroll_layout)

        # 4. Sistema Estructural
        self._add_structural_system_section(scroll_layout)

        # 5. Materiales y Secciones
        self._add_materials_section(scroll_layout)

        # 6. Cargas
        self._add_loads_section(scroll_layout)

        scroll_layout.addStretch()  # Empujar todo hacia arriba

        scroll_area.setWidget(content_widget)
        main_layout.addWidget(scroll_area)

    def _add_header_section(self, layout):
        container = QWidget()
        h_layout = QVBoxLayout(container)
        h_layout.setContentsMargins(0, 0, 0, 10)

        title = QLabel("Resumen del Modelo")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")

        subtitle = QLabel(
            "Visión general de la configuración y geometría antes del análisis."
        )
        subtitle.setStyleSheet("font-size: 14px; color: #a1a1aa;")

        h_layout.addWidget(title)
        h_layout.addWidget(subtitle)
        layout.addWidget(container)

    def _add_general_info_section(self, layout):
        group = self._create_section_group("1. Información General")
        grid = QGridLayout()
        grid.setHorizontalSpacing(40)
        grid.setVerticalSpacing(15)

        # Datos estáticos de ejemplo
        self._add_info_row(
            grid, 0, "Nombre del Proyecto", "Edificio Multifamiliar Torre A"
        )
        self._add_info_row(
            grid, 0, "Archivo .EDB", "C:/Proyectos/TorreA_v12.edb", col_offset=2
        )
        self._add_info_row(grid, 1, "Versión ETABS", "21.0.0")
        self._add_info_row(grid, 1, "Sistema de Unidades", "MKS (Ton-m)", col_offset=2)
        self._add_info_row(grid, 2, "Norma de Diseño", "ACI 318-19")
        self._add_info_row(
            grid, 2, "Última Modificación", "20/01/2026 10:30 AM", col_offset=2
        )

        group.setLayout(grid)
        layout.addWidget(group)

    def _add_geometry_section(self, layout):
        group = self._create_section_group("2. Geometría Global")
        grid = QGridLayout()
        grid.setHorizontalSpacing(40)
        grid.setVerticalSpacing(15)

        self._add_metric_card(grid, 0, 0, "Número de Pisos", "15")
        self._add_metric_card(grid, 0, 1, "Altura Total", "45.5 m")
        self._add_metric_card(grid, 0, 2, "Altura Típica", "3.0 m")
        self._add_metric_card(grid, 1, 0, "Área Total", "12,500 m²")
        self._add_metric_card(grid, 1, 1, "Área Promedio/Piso", "850 m²")
        self._add_metric_card(grid, 1, 2, "Ejes X / Y", "8 / 6")

        group.setLayout(grid)
        layout.addWidget(group)

    def _add_structural_system_section(self, layout):
        group = self._create_section_group("3. Sistema Estructural")
        vbox = QVBoxLayout()

        # Lista de características
        hbox = QHBoxLayout()
        hbox.setSpacing(20)

        sys_label = QLabel(
            "• Sistema Lateral: <b>Muros Estructurales (Muros de Corte)</b>"
        )
        sys_label.setStyleSheet("color: #e2e8f0; font-size: 13px;")

        diaphragm_label = QLabel("• Diafragmas: <b>Rígidos en todos los niveles</b>")
        diaphragm_label.setStyleSheet("color: #e2e8f0; font-size: 13px;")

        hbox.addWidget(sys_label)
        hbox.addWidget(diaphragm_label)
        hbox.addStretch()

        vbox.addLayout(hbox)
        group.setLayout(vbox)
        layout.addWidget(group)

    def _add_materials_section(self, layout):
        group = self._create_section_group("4. Materiales y Secciones")
        grid = QGridLayout()

        # Resumen simple
        self._add_info_row(grid, 0, "Material Dominante", "Concreto f'c=280 kg/cm²")
        self._add_info_row(
            grid, 0, "Acero de Refuerzo", "Grado 60 (Fy=4200)", col_offset=2
        )

        label_stats = QLabel(
            "Inventario: 12 Vigas, 5 Columnas, 3 Muros, 2 Losas definidas."
        )
        label_stats.setStyleSheet(
            "color: #94a3b8; font-style: italic; margin-top: 10px;"
        )
        grid.addWidget(label_stats, 1, 0, 1, 4)

        group.setLayout(grid)
        layout.addWidget(group)

    def _add_loads_section(self, layout):
        group = self._create_section_group("5. Cargas Definidas")
        vbox = QVBoxLayout()

        l1 = QLabel("• Patrones: Peso Propio, Carga Muerta, Viva, Sismo XX, Sismo YY")
        l1.setStyleSheet("color: #e2e8f0;")

        l2 = QLabel("• Normativa Sísmica: E.030 (Perú)")
        l2.setStyleSheet("color: #e2e8f0;")

        l3 = QLabel("• Factores: Z=0.45, U=1.0, S=1.05 (S1), R=6")
        l3.setStyleSheet("color: #e2e8f0;")

        vbox.addWidget(l1)
        vbox.addWidget(l2)
        vbox.addWidget(l3)

        group.setLayout(vbox)
        layout.addWidget(group)

    # --- HELPERS ---

    def _create_section_group(self, title):
        group = QGroupBox(title)
        group.setStyleSheet(
            """
            QGroupBox {
                font-weight: bold;
                border: 1px solid #334155;
                border-radius: 6px;
                margin-top: 12px;
                padding-top: 25px;
                font-size: 14px;
                color: #60a5fa;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """
        )
        return group

    def _add_info_row(self, layout, row, label_text, value_text, col_offset=0):
        lbl = QLabel(label_text)
        lbl.setStyleSheet("color: #94a3b8; font-weight: 500;")

        val = QLabel(value_text)
        val.setStyleSheet("color: #f1f5f9; font-weight: bold;")

        layout.addWidget(lbl, row, col_offset)
        layout.addWidget(val, row, col_offset + 1)

    def _add_metric_card(self, layout, row, col, label, value):
        container = QFrame()
        container.setStyleSheet(
            """
            background-color: #1e293b;
            border-radius: 8px;
            padding: 10px;
        """
        )
        v = QVBoxLayout(container)
        v.setContentsMargins(0, 0, 0, 0)
        v.setSpacing(5)

        label = QLabel(label)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("color: #94a3b8; font-size: 12px;")

        val = QLabel(value)
        val.setAlignment(Qt.AlignmentFlag.AlignCenter)
        val.setStyleSheet("color: #38bdf8; font-size: 18px; font-weight: bold;")

        v.addWidget(val)
        v.addWidget(label)

        layout.addWidget(container, row, col)
