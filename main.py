import sys

# 3rd Party
from PySide6.QtWidgets import QApplication, QWidget

# Local
from main_ui import Interface
from styles.themes import ThemeManager, ThemeType
from components.Sidebar import MenuItemProp

from PySide6.QtCore import QTimer

# importar el header
from components.Header import Header

# importar el cliente de ETTABS
from services.EttapsApiClient import EtabsService

# Importar páginas (Nueva estructura)
from pages.main.Home_page import HomePage

# from pages.main.Demo_page import DemoPage
from pages.config.General_config import GeneralConfigPage

# =============================================================================
# CONTROLADOR PRINCIPAL
# =============================================================================


class Ventana(Interface):
    def __init__(self):
        super().__init__()
        # 1. intanciar header
        self.header: Header = self.get_header()

        # 2. instanciar Servicios:
        self.etabs_service = EtabsService()
        self.etabs_service.connection_changed.connect(self.header.set_etabs_status)
        
        # 3. Registrar Páginas
        # Usamos la sintaxis directa: registramos y guardamos la referencia en una sola línea
        self.homePage = self.register_page(
            MenuItemProp("Home", "home.svg", HomePage(), "fixed")
        )

        # 4. Registrar Configuración
        self.generalConfigPage = self.register_config("General", GeneralConfigPage())

        # Opcional: Probar navegación a config
        # self.navigate_to_config(self.generalConfigPage)

        # 5. Configurar Auto-Refresco
        self._setup_timers()

    def _setup_timers(self):
        """Configura los timers para tareas en segundo plano (polling)."""
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update_etabs_status)
        self.timer.start(2000)  # Ejecutar cada 2000ms (2 segundos)
        
        # Primera ejecución inmediata
        self._update_etabs_status()

    def _update_etabs_status(self):
        """
        Método periódico que verifica el estado de ETABS.
        1. Si no estamos conectados, intenta conectar.
        2. Si estamos conectados, actualiza la información (archivo, candado).
        """
        # Si no estamos conectados, intentar conectar de forma silenciosa
        if not self.etabs_service.is_connected:
            self.etabs_service.connect_to_etabs()
        
        # Si estamos conectados (o nos acabamos de conectar)
        if self.etabs_service.is_connected:
            # Obtener datos frescos
            filename = self.etabs_service.get_model_filename()
            locked = self.etabs_service.get_model_lock_status()
            
            # Actualizar Header
            self.header.set_file_name(filename)
            self.header.set_lock_status(locked)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    initial_theme = ThemeType.GRAY
    theme_manager = ThemeManager(initial_theme)
    theme_manager.apply_theme(initial_theme)

    windows = Ventana()
    windows.show()
    sys.exit(app.exec())
