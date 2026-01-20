import functools
import os
import comtypes.client


def ensure_connected(func):
    """Decorador: asegura que `self` esté conectado antes de ejecutar el método.
    Intenta conectar/reconectar llamando a `self.connect()` y valida con
    `self.verify_connection()`. Lanza `RuntimeError` si no es posible.
    """

    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not getattr(self, "_is_connected", False) or not getattr(
            self, "_sap_model", None
        ):
            if not self.connect():
                raise RuntimeError("No se pudo conectar a ETABS")
        else:
            if not self.verify_connection():
                if not self.connect():
                    raise RuntimeError("Conexión perdida y reconexión fallida")
        return func(self, *args, **kwargs)

    return wrapper


class EtabsConnectionManager:
    """
    Responsabilidad: gestionar la conexión y operaciones con la API de ETABS
    siguiendo una arquitectura de 4 regiones.
    """

    def __init__(self):
        self._sap_model = None
        self._is_connected = False

    # Propiedad segura para acceder al SapModel
    @property
    def sap_model(self):
        """Devuelve el objeto SapModel si la conexión está activa.
        Lanza `RuntimeError` si no hay conexión.
        """
        if not self._is_connected or not self._sap_model:
            raise RuntimeError("Conexión con ETABS no establecida")
        return self._sap_model

    # ==========================
    # 1. CORE (Conexión)
    # ==========================
    def connect(self) -> bool:
        """
        Establece conexión con una instancia de ETABS abierta.
        Retorna True si la conexión es exitosa, False en caso contrario.
        """
        if self._is_connected:
            return True
        try:
            # crear objeto auxiliar API

            helper = comtypes.client.CreateObject("ETABSv1.Helper")
            helper = helper.QueryInterface(comtypes.gen.ETABSv1.cHelper)
            etabs_obj = helper.GetObject("CSI.ETABS.API.ETABSObject")

            # Verificación crítica: Si ETABS no está abierto, GetObject puede devolver None
            if etabs_obj is None:
                print("No se encontró una instancia activa de ETABS.")
                self.shutdown()
                return False

            self._sap_model = etabs_obj.SapModel
            self._is_connected = True
            print("Conexión con ETABS establecida.")
            return True
        except (comtypes.COMError, OSError) as e:
            print(f"Error de conexión: {e}")
            self.shutdown()
            return False

    def shutdown(self) -> None:
        """Cierra la conexión con ETABS."""
        self._sap_model = None
        self._is_connected = False
        print("Conexión cerrada.")

    def verify_connection(self) -> bool:
        """
        Verifica si la conexión sigue activa intentando acceder a una propiedad del modelo.
        Si falla, cierra la sesión.
        """
        if not self._is_connected or not self._sap_model:
            return False

        try:
            # Intentamos leer una propiedad simple para ver si el objeto COM responde
            _ = self._sap_model.GetModelFilename()
            return True
        except (comtypes.COMError, OSError):
            print("Se detectó que la conexión con ETABS se ha perdido.")
            self.shutdown()
            return False

    # Context manager support: conecta al entrar y cierra al salir
    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.shutdown()
        return False

    @ensure_connected
    def call_sap(self, callable_or_name, *args, **kwargs):
        """Helper para invocar métodos/funciones del objeto SapModel.
        `callable_or_name` puede ser una cadena con el nombre del método o
        un callable ya resuelto. Asegura conexión antes de la invocación.
        """
        model = self._sap_model
        if isinstance(callable_or_name, str):
            target = getattr(model, callable_or_name)
        else:
            target = callable_or_name
        return target(*args, **kwargs)


if __name__ == "__main__":
    etabs_manager = EtabsConnectionManager()

    while True:
        # Verificación automática en cada ciclo si ya estamos conectados
        if etabs_manager._is_connected:
            if not etabs_manager.verify_connection():
                print("Estado: Desconectado forzosamente.")

        comando = (
            input("Escribe 'conectar', 'desconectar', 'estado' o 'parar': ")
            .strip()
            .lower()
        )

        if comando == "conectar":
            etabs_manager.connect()
        elif comando == "desconectar":
            etabs_manager.shutdown()
        elif comando == "estado":
            if etabs_manager.verify_connection():
                print("Estado: Conectado y respondiendo.")
            else:
                print("Estado: Desconectado.")
        elif comando == "parar":
            etabs_manager.shutdown()
            print("Saliendo del programa...")
            break
        else:
            print("Comando no reconocido.")
