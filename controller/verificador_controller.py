import threading

from datetime import datetime
from tkinter import filedialog

from controller.constants import *

class CheckerController:
    """Controlador: Coordina la vista y el modelo"""
    
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.scan_thread = None
        
        # Conectar callbacks de la vista
        self.view.on_browse = self.handle_browse
        self.view.on_scan = self.handle_scan
        self.view.on_stop = self.handle_stop
        self.view.on_export = self.handle_export
        self.view.on_clear = self.handle_clear
    
    def handle_browse(self):
        """Maneja la selección de directorio"""
        self.view.browse_directory()
    
    def handle_scan(self):
        """Inicia el escaneo en un thread separado"""
        path = self.view.path_var.get()
        
        if not path:
            self.view.show_error(ERROR_NO_PATH)
            return
        
        if not self.model.set_root_path(path):
            self.view.show_error(ERROR_INVALID_PATH)
            return
        
        # Iniciar escaneo en thread separado
        self.view.set_scanning_state(True)
        self.view.update_status(STATUS_SCANNING)
        self.view.clear_results()
        
        self.scan_thread = threading.Thread(target=self._run_scan, daemon=True)
        self.scan_thread.start()
    
    def _run_scan(self):
        """Ejecuta el escaneo (en thread separado)"""
        try:
            def update_progress(count):
                self.view.update_status(STATUS_SCANNING_PROGRESS.format(count=count))
            
            report = self.model.scan_directory(progress_callback=update_progress)
            
            # Actualizar UI en el thread principal
            self.view.root.after(0, self._show_results, report)
        except Exception as e:
            self.view.root.after(0, self.view.show_error, ERROR_SCAN_FAILED.format(error=str(e)))
        finally:
            self.view.root.after(0, self.view.set_scanning_state, False)
    
    def _show_results(self, report):
        """Muestra los resultados en la vista"""
        self.view.display_results(report)
        self.view.update_status(STATUS_COMPLETED.format(count=report['problemas_totales']))
    
    def handle_stop(self):
        """Detiene el escaneo en curso"""
        self.model.stop_scan()
        self.view.update_status(STATUS_COMPLETED)
    
    def handle_export(self):
        """Exporta los resultados a CSV"""
        if not self.model.problematic_paths:
            self.view.show_info(ERROR_NO_RESULTS)
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"reporte_rutas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        
        if file_path:
            output = self.model.export_to_csv(file_path)
            if output:
                self.view.show_success(SUCCESS_EXPORT(path=output))
    
    def handle_clear(self):
        """Limpia los resultados"""
        self.view.clear_results()
        self.view.path_var.set("")
        self.view.update_status(STATUS_READY)
        self.model.problematic_paths = []