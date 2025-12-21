# Verificador de Rutas para Backup Microsoft
Identifica archivos que fallarían en OneDrive/SharePoint por rutas largas, nombres extensos, caracteres inválidos o nombres reservados del sistema. Desarrollado con Python y Tkinter usando arquitectura MVC.

# Características principales
* Escaneo recursivo de directorios
* Exportación a CSV
* Interfaz gráfica intuitiva
* Detección de rutas extensas
* Identificación de caracteres inválidos

# Requisitos
* Python 3.8+
* Tkinter (incluido con Python)

# Instalación
1. Clona el repositorio
```
git clone https://github.com/tu-usuario/verificador-rutas.git
cd verificador-rutas
```

2. Crea y activa el entorno virtual
```
python -m venv venv
source venv/bin/activate
```

3. Ejecuta la aplicación
```
python main.py
```

# Uso
1. Seleccionar directorio a analizar
2. Click en "Iniciar Análisis"
3. Revisar resultados
4. Exportar reporte (opcional)