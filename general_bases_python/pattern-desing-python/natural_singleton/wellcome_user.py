import SingletonConfig

def show_wellcome():
    print(f"Bienvenido {SingletonConfig.current_user}")
    print(f"Modo oscuro activo: {SingletonConfig.preferences["dark_mode"]}")