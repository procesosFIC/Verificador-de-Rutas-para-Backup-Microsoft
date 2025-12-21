import os
from pathlib import Path
from typing import List, Dict
import csv
from datetime import datetime

from models.constants import *


class PathCheckerModel:
    """Modelo: Lógica de negocio para verificación de rutas"""
    def __init__(self):
        self.root_path = None
        self.problematic_paths = []
        self.total_files = 0
        self.total_dirs = 0
        self.is_scanning = False
    
    def set_root_path(self, path: str) -> bool:
        """Establece la ruta raíz y valida su existencia"""
        if not os.path.exists(path):
            return False
        self.root_path = Path(path).resolve()
        return True
    
    def scan_directory(self, progress_callback=None) -> Dict:
        """Escanea el directorio y reporta progreso"""
        self.is_scanning = True
        self.problematic_paths = []
        self.total_files = 0
        self.total_dirs = 0
        
        try:
            for root, dirs, files in os.walk(self.root_path):
                if not self.is_scanning:
                    break
                
                self.total_dirs += len(dirs)
                
                for dir_name in dirs:
                    dir_path = Path(root) / dir_name
                    self._check_path(dir_path, is_file=False)
                
                for file_name in files:
                    self.total_files += 1
                    file_path = Path(root) / file_name
                    self._check_path(file_path, is_file=True)
                    
                    if progress_callback and self.total_files % 10 == 0:
                        progress_callback(self.total_files)
            
            return self._generate_report()
        finally:
            self.is_scanning = False
    
    def stop_scan(self):
        """Detiene el escaneo en curso"""
        self.is_scanning = False
    
    def _check_path(self, path: Path, is_file: bool):
        """Verifica si una ruta cumple con los límites"""
        full_path = str(path)
        path_length = len(full_path)
        name_length = len(path.name)
        
        issues = []
        severity = "NORMAL"
        #CRTICO: La ruta excede los caracteres permitidos
        print(f"Path: {path_length}     Max Path: {MAX_PATH_LENGTH}")
        if path_length > MAX_PATH_LENGTH:
            issues.append(TOO_LONG_PATH.format(max_path_length=MAX_PATH_LENGTH))
            severity = "CRÍTICO"
        
        # CRITICO: El nombre de archivo excede los caracteres permitidos
        print(f"Name: {name_length}     Max Path: {MAX_FILENAME_LENGTH}")
        if name_length > MAX_FILENAME_LENGTH:
            issues.append(TOO_LONG_FILENAME.format(max_filename_length=MAX_FILENAME_LENGTH))
            severity = "CRÍTICO"
        
        found_invalid = [c for c in INVALID_CHARS if c in path.name]
        if found_invalid:
            invalid_chars = ', '.join(found_invalid)
            issues.append(FOUND_INVALID_CHARS.format(inv_chars=invalid_chars))
            severity = "ALTO" if severity == "NORMAL" else severity
        
        if path.stem.upper() in RESERVED_NAMES or path.name in RESERVED_NAMES:
            issues.append(FOUND_RESERVED_NAME)
            severity = "ALTO" if severity == "NORMAL" else severity
        
        if issues:
            self.problematic_paths.append({
                'tipo': 'Archivo' if is_file else 'Directorio',
                'ruta': full_path,
                'longitud_ruta': path_length,
                'longitud_nombre': name_length,
                'problemas': ' | '.join(issues),
                'severidad': severity,
                'ruta_relativa': str(full_path)
            })
    
    def _generate_report(self) -> Dict:
        """Genera reporte con estadísticas"""
        critical = sum(1 for p in self.problematic_paths if p['severidad'] == 'CRÍTICO')
        high = sum(1 for p in self.problematic_paths if p['severidad'] == 'ALTO')
        
        return {
            'total_archivos': self.total_files,
            'total_directorios': self.total_dirs,
            'problemas_totales': len(self.problematic_paths),
            'problemas_criticos': critical,
            'problemas_altos': high,
            'rutas_problematicas': self.problematic_paths
        }
    
    def export_to_csv(self, output_file: str = None) -> str:
        """Exporta resultados a CSV"""
        if not self.problematic_paths:
            return None
        
        if not output_file:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = EXPORT_NAME.format(datetime=timestamp)
        
        with open(output_file, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'severidad', 'tipo', 'ruta_relativa', 'longitud_ruta', 
                'longitud_nombre', 'problemas', 'ruta'
            ])
            writer.writeheader()
            writer.writerows(self.problematic_paths)
        
        return output_file
