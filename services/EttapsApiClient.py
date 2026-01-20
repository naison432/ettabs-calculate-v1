import functools
import comtypes.client
from PySide6.QtCore import QObject, Signal


# ==========================================
# DECORADOR DE SEGURIDAD
# ==========================================
def etabs_safe_execute(func):
    """
    Decorador que envuelve las llamadas a la API de ETABS.
    Si ocurre un error COM (ETABS se cerró o falló), emite una señal y desconecta.
    """

    @functools.wraps(func)
    # *args y **kwargs significan: "Cualquier dato que le ibas a pasar a la función"
    def wrapper(self, *args, **kwargs):
        # 1. Verificar si estamos conectados antes de intentar nada
        # --- PASO 1: Chequeo de seguridad ---
        # Como 'wrapper' está dentro de la clase, recibe 'self'.
        # Podemos ver si la clase cree que está conectada.
        if not self.is_connected or not self.sap_model:
            self.error_occurred.emit("No hay conexión activa con ETABS.")
            return None

        try:
            # 2. Intentar ejecutar la función original
            return func(self, *args, **kwargs)

        except (comtypes.COMError, OSError) as e:
            # 3. Si falla: Reportar a Qt y Apagar
            error_msg = f"Error crítico de ETABS: {str(e)}"
            print(f"[API ERROR] {error_msg}")

            # Emitir señal a la UI para que muestre una alerta
            self.connection_lost.emit()
            self.error_occurred.emit(error_msg)

            # Forzar cierre de sesión local
            self.shutdown()
            return None

    return wrapper


# ==========================================
# CLASE GESTORA (Servicio)
# ==========================================
class EtabsService(QObject):
    # Señales para comunicarse con la UI (Ventanas)
    connection_changed = Signal(bool)  # True=Conectado, False=Desconectado
    connection_lost = Signal()  # Se disparó un error fatal
    error_occurred = Signal(str)  # Mensaje de error para mostrar en un QMessageBox

    def __init__(self):
        super().__init__()
        self._sap_model = None
        self._etabs_object = None
        self._is_connected = False

    @property
    def is_connected(self):
        return self._is_connected

    @property
    def sap_model(self):
        return self._sap_model

    # --- ZONA CORE: Conexión (Sin decorador, maneja sus propios errores) ---
    def connect_to_etabs(self):
        if self._is_connected:
            return True

        try:
            helper = comtypes.client.CreateObject("ETABSv1.Helper")
            helper = helper.QueryInterface(comtypes.gen.ETABSv1.cHelper)

            # Intentar conectar a instancia activa
            self._etabs_object = helper.GetObject("CSI.ETABS.API.ETABSObject")
            
            if not self._etabs_object:
                self.error_occurred.emit("No se encontró una instancia activa de ETABS.")
                return False

            self._sap_model = self._etabs_object.SapModel

            self._is_connected = True
            self.connection_changed.emit(True)  # Avisar a la UI
            print(">> Conectado a ETABS")
            return True

        except (OSError, comtypes.COMError):
            self.error_occurred.emit("No se encontró ETABS abierto.")
            return False

    def shutdown(self):
        self._sap_model = None
        self._etabs_object = None
        self._is_connected = False
        self.connection_changed.emit(False)  # Avisar a la UI
        print(">> Desconectado")

    # --- ZONA DE ACCIÓN: Métodos protegidos por el decorador ---
    
    

    @etabs_safe_execute
    def get_model_filename(self):
        """Devuelve el nombre del archivo del modelo actual."""
        return self._sap_model.GetModelFilename()

    @etabs_safe_execute
    def get_model_lock_status(self):
        """Devuelve True si el modelo está bloqueado (analizado), False si no."""
        return self._sap_model.GetModelIsLocked()

    @etabs_safe_execute
    def count_frames(self):
        """Ejemplo: Contar elementos Frame."""
        return self._sap_model.FrameObj.Count()
