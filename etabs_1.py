import functools
import os
import comtypes.client


class EtabsConnectionManager:
    """
    Responsabilidad: gestionar la conexión y operaciones con la API de ETABS
    siguiendo una arquitectura de 4 regiones.
    """

    def __init__(self):
        self._sap_model = None
        self._is_connected = False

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


if __name__ == "__main__":
    etabs_manager = EtabsConnectionManager()
    etabs_manager.connect()
    etabs_manager.shutdown()
