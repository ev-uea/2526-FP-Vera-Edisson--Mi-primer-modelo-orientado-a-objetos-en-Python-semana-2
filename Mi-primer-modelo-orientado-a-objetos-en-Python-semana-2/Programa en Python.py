# ACTIVIDAD: PROGRAMACIÓN ORIENTADA A OBJETOS EN PYTHON

class RouterFibraOptica:

    def __init__(self, marca: str, modelo: str, max_dispositivos: int):

        self.marca = marca
        self.modelo = modelo
        self.max_dispositivos = max_dispositivos
        self.encendido = False
        self.dispositivos_conectados = 0

    def encender_dispositivo(self):

        if not self.encendido:
            self.encendido = True
            print(f"[+] El router {self.marca} {self.modelo} se ha encendido correctamente.")
        else:
            print(f"[!] El router {self.marca} {self.modelo} ya estaba encendido.")

    def conectar_usuario(self):

        if not self.encendido:
            print(f"[-] Error: No se puede conectar. El router {self.marca} está apagado.")
            return

        if self.dispositivos_conectados < self.max_dispositivos:
            self.dispositivos_conectados += 1
            print(f"[Conexión] Dispositivo emparejado con éxito. "
                  f"Total conectados: {self.dispositivos_conectados}/{self.max_dispositivos}")
        else:
            print(f"[!] Alerta: Se ha alcanzado el límite máximo de dispositivos ({self.max_dispositivos}).")

if __name__ == "__main__":
    print("--- INICIANDO SIMULACIÓN DE DISPOSITIVOS --- \n")

    print("-> Configurando primer dispositivo:")
    router_hogar = RouterFibraOptica(marca="Huawei", modelo="HG8245H", max_dispositivos=3)
    router_hogar.encender_dispositivo()
    router_hogar.conectar_usuario()
    router_hogar.conectar_usuario()

    print("\n" + "-" * 40 + "\n")

    print("-> Configurando segundo dispositivo:")
    router_oficina = RouterFibraOptica(marca="ZTE", modelo="F670L", max_dispositivos=15)
    # Intentar conectar sin encender para probar la lógica del código
    router_oficina.conectar_usuario()
    router_oficina.encender_dispositivo()
    router_oficina.conectar_usuario()

    print("\n--- SIMULACIÓN FINALIZADA CON ÉXITO ---")