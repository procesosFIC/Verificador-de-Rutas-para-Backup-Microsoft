import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext

from views.constants import *


class MainView:
    """Vista: Interfaz gráfica de usuario"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(VIEW_TITLE)
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        
        # Variables
        self.path_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Listo")
        
        # Callbacks (se configurarán desde el controlador)
        self.on_browse = None
        self.on_scan = None
        self.on_stop = None
        self.on_export = None
        self.on_clear = None
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar pesos para redimensionamiento
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # === Sección de ruta ===
        ttk.Label(main_frame, text=PATH_INPUT_MSG, font=('Arial', 10, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=5
        )
        
        path_frame = ttk.Frame(main_frame)
        path_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        path_frame.columnconfigure(0, weight=1)
        
        self.path_entry = ttk.Entry(path_frame, textvariable=self.path_var, font=('Arial', 10))
        self.path_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        self.browse_btn = ttk.Button(path_frame, text=BTN_INPUT, command=self._handle_browse)
        self.browse_btn.grid(row=0, column=1)
        
        # === Botones de acción ===
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=3, pady=10)
        
        self.scan_btn = ttk.Button(button_frame, text=BTN_START, 
                                    command=self._handle_scan, style='Accent.TButton')
        self.scan_btn.grid(row=0, column=0, padx=5)
        
        self.stop_btn = ttk.Button(button_frame, text=BTN_STOP, 
                                    command=self._handle_stop, state='disabled')
        self.stop_btn.grid(row=0, column=1, padx=5)
        
        self.export_btn = ttk.Button(button_frame, text=BTN_EXPORT, 
                                      command=self._handle_export, state='disabled')
        self.export_btn.grid(row=0, column=2, padx=5)
        
        self.clear_btn = ttk.Button(button_frame, text=BTN_CLEAR, 
                                     command=self._handle_clear)
        self.clear_btn.grid(row=0, column=3, padx=5)
        
        # === Frame de resultados ===
        results_frame = ttk.LabelFrame(main_frame, text=RESULTS_TITLE, padding="5")
        results_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(1, weight=1)
        
        # Estadísticas
        self.stats_label = ttk.Label(results_frame, text="", font=('Arial', 9))
        self.stats_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        # Área de texto con scroll
        self.results_text = scrolledtext.ScrolledText(
            results_frame, 
            wrap=tk.WORD, 
            font=('Consolas', 9),
            height=20,
        )
        self.results_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar tags para colores
        self.results_text.tag_config('critical', foreground='red', font=('Consolas', 9, 'bold'))
        self.results_text.tag_config('high', foreground='orange', font=('Consolas', 9, 'bold'))
        self.results_text.tag_config('header', foreground='blue', font=('Consolas', 9, 'bold'))
        self.results_text.tag_config('success', foreground='green', font=('Consolas', 9, 'bold'))
        
        # === Barra de estado ===
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        status_frame.columnconfigure(0, weight=1)
        
        self.status_label = ttk.Label(status_frame, textvariable=self.status_var, 
                                       relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        self.progress_bar = ttk.Progressbar(status_frame, mode='indeterminate')
        self.progress_bar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
    
    def _handle_browse(self):
        if self.on_browse:
            self.on_browse()
    
    def _handle_scan(self):
        if self.on_scan:
            self.on_scan()
    
    def _handle_stop(self):
        if self.on_stop:
            self.on_stop()
    
    def _handle_export(self):
        if self.on_export:
            self.on_export()
    
    def _handle_clear(self):
        if self.on_clear:
            self.on_clear()
    
    def browse_directory(self):
        """Abre diálogo para seleccionar directorio"""
        directory = filedialog.askdirectory(title="Seleccionar directorio a analizar")
        if directory:
            self.path_var.set(directory)
            return directory
        return None
    
    def show_error(self, message):
        """Muestra mensaje de error"""
        messagebox.showerror("Error", message)
    
    def show_info(self, message):
        """Muestra mensaje informativo"""
        messagebox.showinfo("Información", message)
    
    def show_success(self, message):
        """Muestra mensaje de éxito"""
        messagebox.showinfo("Éxito", message)
    
    def set_scanning_state(self, is_scanning):
        """Cambia el estado de la interfaz durante el escaneo"""
        if is_scanning:
            self.scan_btn.config(state='disabled')
            self.stop_btn.config(state='normal')
            self.browse_btn.config(state='disabled')
            self.export_btn.config(state='disabled')
            self.progress_bar.start(10)
        else:
            self.scan_btn.config(state='normal')
            self.stop_btn.config(state='disabled')
            self.browse_btn.config(state='normal')
            self.export_btn.config(state='normal')
            self.progress_bar.stop()
    
    def update_status(self, message):
        """Actualiza la barra de estado"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def display_results(self, report):
        """Muestra los resultados del análisis"""
        self.results_text.delete(1.0, tk.END)
        
        # Estadísticas
        stats_text = (
            f"📊 Archivos: {report['total_archivos']} | "
            f"Directorios: {report['total_directorios']} | "
            f"Problemas: {report['problemas_totales']} "
            f"(🔴 {report['problemas_criticos']} críticos, "
            f"🟠 {report['problemas_altos']} altos)"
        )
        self.stats_label.config(text=stats_text)
        
        # Resultados detallados
        self.results_text.config(state="normal")
        if report['problemas_totales'] == 0:
            self.results_text.insert(tk.END, "✅ ANÁLISIS COMPLETADO\n\n", 'success')
            self.results_text.insert(tk.END, 
                "No se encontraron problemas. Todos los archivos y directorios "
                "cumplen con los requisitos para backup en Microsoft OneDrive/SharePoint."
            )
            self.export_btn.config(state='disabled')
        else:
            self.results_text.insert(tk.END, "⚠️  PROBLEMAS ENCONTRADOS\n\n", 'header')
            self.results_text.insert(tk.END, 
                f"Se encontraron {report['problemas_totales']} rutas con problemas:\n\n"
            )
            
            for idx, item in enumerate(report['rutas_problematicas'], 1):
                severity_tag = 'critical' if item['severidad'] == 'CRÍTICO' else 'high'
                icon = '🔴' if item['severidad'] == 'CRÍTICO' else '🟠'
                
                self.results_text.insert(tk.END, f"[{idx}] {icon} {item['tipo']}\n", severity_tag)
                self.results_text.insert(tk.END, f"    Ruta: {item['ruta_relativa']}\n")
                self.results_text.insert(tk.END, 
                    f"    Longitud: {item['longitud_ruta']} caracteres "
                    f"(nombre: {item['longitud_nombre']})\n"
                )
                self.results_text.insert(tk.END, f"    Problemas: {item['problemas']}\n\n")
            
            self.export_btn.config(state='normal')
        self.results_text.config(state="disabled")
    
    def clear_results(self):
        """Limpia los resultados"""
        self.results_text.config(state="normal")
        self.results_text.delete(1.0, tk.END)
        self.stats_label.config(text="")
        self.export_btn.config(state='disabled')