## LÍMITES DE MICROSOFT 
MAX_PATH_LENGTH = 400           # Longitud máxima de ruta completa
MAX_FILENAME_LENGTH = 255       # Longitud máxima del nombre de archivo

## Caracteres no permitidos
INVALID_CHARS = ['<', '>', ':', '"', '|', '?', '*']
RESERVED_NAMES = ['CON', 'PRN', 'AUX', 'NUL', 'COM1', 'COM2', 'COM3', 
                    'COM4', 'LPT1', 'LPT2', 'desktop.ini', '.lock']


## Mensajes de éxito
SUCCESS_NO_PROBLEMS = """✅ ANÁLISIS COMPLETADO

No se encontraron problemas. Todos los archivos y directorios 
cumplen con los requisitos para backup en Microsoft OneDrive/SharePoint."""


## Mensajes de error
TOO_LONG_PATH = "Ruta excede {max_path_length} caracteres"
TOO_LONG_FILENAME = "Nombre excede {max_filename_length} caracteres"


## Issues
FOUND_INVALID_CHARS = "Caracteres inválidos: {inv_chars}"   # Se encontraron caracteres invalidos en directorio
FOUND_RESERVED_NAME = "Nombre reservado del sistema"

## Headers de resultados
RESULTS_HEADER = "⚠️  PROBLEMAS ENCONTRADOS"
RESULTS_SUMMARY = "Se encontraron {count} rutas con problemas:\n"

## Nombre del archivo csv
EXPORT_NAME = "reporte_rutas_{datetime}.csv"