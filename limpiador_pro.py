import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import re
import os
import sys
from datetime import datetime

class LimpiadorProApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔒 Limpiador Pro v4.0 - Sin Duplicados")
        self.root.geometry("850x650")
        self.root.resizable(False, False)
        self.root.configure(bg='#f5f6fa')
        
        self.archivos = []
        self.ruta_salida = ""
        
        self._crear_interfaz()
        
    def _crear_interfaz(self):
        # Header
        header = tk.Frame(self.root, bg='#2c3e50', height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="🔹 LIMPIEZA AVANZADA - Elimina Duplicados", 
                 font=("Segoe UI", 14, "bold"), bg="#2c3e50", fg="#ecf0f1").pack(pady=10)
        
        tk.Label(header, text="Formato: 1234567890123456| 12/25| 123", 
                 font=("Consolas", 9), bg="#34495e", fg="#bdc3c7").pack()
        
        # Frame principal
        main_frame = tk.Frame(self.root, padx=25, pady=20, bg='#f5f6fa')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Info
        tk.Label(main_frame, 
                text="✅ Elimina duplicados automáticamente | Mantiene solo registros únicos",
                font=("Segoe UI", 9), bg='#fff3cd', fg='#856404', 
                padx=10, pady=5, anchor="w", relief=tk.SOLID, borderwidth=1).pack(fill=tk.X, pady=(0, 15))
        
        # Archivos
        tk.Label(main_frame, text="📂 ARCHIVOS DE ENTRADA:", 
                font=("Segoe UI", 11, "bold"), bg='#f5f6fa', fg='#2c3e50').pack(anchor="w")
        
        list_frame = tk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.lista = tk.Listbox(list_frame, height=8, font=("Consolas", 9), 
                               bg='#ffffff', selectbackground='#3498db',
                               yscrollcommand=scrollbar.set)
        self.lista.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.lista.yview)
        
        # Botones
        btn_frame = tk.Frame(main_frame, bg='#f5f6fa')
        btn_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(btn_frame, text="➕ Agregar", command=self._agregar, 
                 bg='#27ae60', fg='white', font=("Segoe UI", 10, "bold"),
                 padx=10, pady=5, relief=tk.FLAT).pack(side=tk.LEFT, padx=3)
        
        tk.Button(btn_frame, text="🗑️ Quitar", command=self._quitar, 
                 bg='#e74c3c', fg='white', font=("Segoe UI", 10, "bold"),
                 padx=10, pady=5, relief=tk.FLAT).pack(side=tk.LEFT, padx=3)
        
        tk.Button(btn_frame, text="🧹 Limpiar", command=self._limpiar_lista, 
                 bg='#95a5a6', fg='white', font=("Segoe UI", 10, "bold"),
                 padx=10, pady=5, relief=tk.FLAT).pack(side=tk.LEFT, padx=3)
        
        # Salida
        tk.Label(main_frame, text="📁 ARCHIVO DE SALIDA:", 
                font=("Segoe UI", 11, "bold"), bg='#f5f6fa', fg='#2c3e50').pack(anchor="w", pady=(15,5))
        
        self.entry_salida = tk.Entry(main_frame, font=("Consolas", 9), bg='#ecf0f1')
        self.entry_salida.pack(fill=tk.X, pady=3)
        
        tk.Button(main_frame, text="📂 Seleccionar destino...", 
                 command=self._elegir_salida, bg='#3498db', fg='white', 
                 font=("Segoe UI", 10, "bold"), pady=5, relief=tk.FLAT).pack(fill=tk.X, pady=5)
        
        # Botón procesar
        self.btn_procesar = tk.Button(main_frame, text="⚡ PROCESAR Y ELIMINAR DUPLICADOS", 
                                     command=self._iniciar, bg='#e67e22', fg='white', 
                                     font=("Segoe UI", 12, "bold"), pady=12, 
                                     state=tk.DISABLED, relief=tk.FLAT)
        self.btn_procesar.pack(fill=tk.X, pady=15)
        
        # Progreso
        self.progreso = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progreso.pack(fill=tk.X, pady=5)
        
        # Estado
        self.lbl_estado = tk.Label(main_frame, text="⏳ Esperando archivos...", 
                                  font=("Segoe UI", 10), fg='#7f8c8d', bg='#f5f6fa',
                                  anchor="w", padx=8, pady=5, relief=tk.SOLID, borderwidth=1)
        self.lbl_estado.pack(fill=tk.X)

    def _agregar(self):
        paths = filedialog.askopenfilenames(
            title="Seleccionar archivos TXT", 
            filetypes=[("Textos", "*.txt"), ("Todos", "*.*")]
        )
        for p in paths:
            if p not in self.archivos:
                self.archivos.append(p)
                self.lista.insert(tk.END, os.path.basename(p))
        self._validar()

    def _quitar(self):
        idx = self.lista.curselection()
        if idx:
            self.archivos.pop(idx[0])
            self.lista.delete(idx[0])
            self._validar()

    def _limpiar_lista(self):
        self.archivos.clear()
        self.lista.delete(0, tk.END)
        self._validar()

    def _elegir_salida(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt", 
            filetypes=[("Textos", "*.txt")], 
            initialfile="resultado_sin_duplicados.txt"
        )
        if path:
            self.ruta_salida = path
            self.entry_salida.delete(0, tk.END)
            self.entry_salida.insert(0, path)
            self._validar()

    def _validar(self):
        valido = bool(self.archivos and self.ruta_salida)
        self.btn_procesar.config(state=tk.NORMAL if valido else tk.DISABLED)
        msg = f"✅ Listo: {len(self.archivos)} archivo(s)" if valido else "⏳ Agrega archivos..."
        self.lbl_estado.config(text=msg, fg="#27ae60" if valido else "#7f8c8d")

    def _iniciar(self):
        self.btn_procesar.config(state=tk.DISABLED)
        self.progreso.start()
        threading.Thread(target=self._procesar, daemon=True).start()

    def _extraer_datos(self, linea):
        """Extrae: NUMERO| MM/AA| CVV"""
        try:
            if not linea or '|' not in linea:
                return None
                
            partes = [p.strip() for p in linea.split('|')]
            if len(partes) < 3:
                return None

            # 1. Buscar tarjeta de 16 dígitos
            tarjeta_match = re.search(r'\b(\d{16})\b', partes[0])
            if not tarjeta_match:
                return None
            tarjeta = tarjeta_match.group(1)

            # 2. Extraer fecha (MM/YY o MM | YY)
            mes, anio = None, None
            p2 = partes[1]
            p3 = partes[2] if len(partes) > 2 else ""
            
            # Caso A: Fecha en formato MM/YY o M/YY en una sola parte
            slash_match = re.match(r'(\d{1,2})/(\d{2,4})', p2)
            if slash_match:
                mes = int(slash_match.group(1))
                anio = int(slash_match.group(2)[-2:])
            else:
                # Caso B: Mes y año separados (MM | YY)
                try:
                    mes = int(p2)
                    anio_match = re.search(r'(\d{2,4})', p3)
                    if anio_match:
                        anio = int(anio_match.group(1)[-2:])
                except:
                    return None

            # Validar mes y año
            if not (1 <= mes <= 12) or not (20 <= anio <= 99):
                return None

            # 3. Extraer CVV (3 dígitos)
            cvv = None
            if len(partes) >= 3:
                if slash_match:
                    cvv_match = re.search(r'\b(\d{3})\b', p3)
                    if cvv_match:
                        cvv = cvv_match.group(1)
                else:
                    if len(partes) >= 4:
                        cvv_match = re.search(r'\b(\d{3})\b', partes[3])
                        if cvv_match:
                            cvv = cvv_match.group(1)
                    else:
                        cvv_match = re.search(r'\b(\d{3})\b', p3)
                        if cvv_match and cvv_match.group(1) != str(anio).zfill(2):
                            cvv = cvv_match.group(1)

            if not cvv:
                return None

            # Formato final: NUMERO| MM/AA| CVV
            return f"{tarjeta}| {mes:02d}/{anio:02d}| {cvv}"
            
        except Exception:
            return None

    def _procesar(self):
        try:
            total_extraidas = 0
            total_duplicados = 0
            registros_vistos = set()
            registros_unicos = []
            
            # Primero extraer todos los registros válidos
            for i, ruta in enumerate(self.archivos, 1):
                self.root.after(0, lambda a=os.path.basename(ruta), b=i, c=len(self.archivos): 
                    self.lbl_estado.config(text=f"🔄 Extrayendo ({b}/{c}): {a}", fg="#3498db"))
                
                try:
                    with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
                        for linea in f:
                            resultado = self._extraer_datos(linea)
                            if resultado:
                                total_extraidas += 1
                                # Verificar si es duplicado
                                if resultado in registros_vistos:
                                    total_duplicados += 1
                                else:
                                    registros_vistos.add(resultado)
                                    registros_unicos.append(resultado)
                except:
                    continue
            
            # Guardar solo los únicos
            self.root.after(0, lambda: self.lbl_estado.config(
                text=f"💾 Guardando {len(registros_unicos)} registros únicos...", 
                fg="#9b59b6"
            ))
            
            with open(self.ruta_salida, "w", encoding="utf-8") as out:
                for registro in registros_unicos:
                    out.write(registro + "\n")
            
            # Calcular estadísticas
            total_unicos = len(registros_unicos)
            porcentaje_dup = (total_duplicados / total_extraidas * 100) if total_extraidas > 0 else 0
            
            # Crear informe detallado
            informe = f"""
╔════════════════════════════════════════════════════════╗
║           📊 INFORME DE PROCESAMIENTO                  ║
║           {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}                    ║
╠════════════════════════════════════════════════════════╣
║  ARCHIVOS PROCESADOS                                   ║
║  • Total archivos: {len(self.archivos)}                                    ║
╠════════════════════════════════════════════════════════╣
║  REGISTROS ENCONTRADOS                                 ║
║  • Total extraídos:     {total_extraidas:,} registros              ║
║  • Únicos (guardados):  {total_unicos:,} registros              ║
║  • Duplicados:          {total_duplicados:,} registros  ({porcentaje_dup:.1f}%)     ║
╠════════════════════════════════════════════════════════╣
║  RESULTADO                                             ║
║  ✅ Se eliminaron {total_duplicados} registros duplicados           ║
║  ✅ Se guardaron {total_unicos} registros únicos                  ║
╠════════════════════════════════════════════════════════╣
║  ARCHIVO DE SALIDA                                     ║
║  {self.ruta_salida[:56]}║
╚════════════════════════════════════════════════════════╝
"""
            
            # Mostrar informe
            self.root.after(0, lambda: messagebox.showinfo(
                "✅ PROCESO COMPLETADO",
                f"📊 RESUMEN:\n\n"
                f"✓ Total extraídos:  {total_extraidas:,}\n"
                f"✓ Únicos:           {total_unicos:,}\n"
                f"✓ Duplicados:       {total_duplicados:,} ({porcentaje_dup:.1f}%)\n\n"
                f"💾 Archivo guardado en:\n{self.ruta_salida}\n\n"
                f"📄 ¿Ver informe completo?",
                parent=self.root
            ))
            
            # Guardar informe en archivo
            ruta_informe = os.path.join(os.path.dirname(self.ruta_salida), 
                                       "informe_procesamiento.txt")
            try:
                with open(ruta_informe, "w", encoding="utf-8") as f:
                    f.write(informe)
            except:
                pass
            
            self.root.after(0, lambda: self.lbl_estado.config(
                text=f"✅ Listo: {total_unicos} únicos | {total_duplicados} duplicados eliminados", 
                fg="#27ae60"
            ))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("❌ Error", str(e)))
        finally:
            self.root.after(0, self._reset)

    def _reset(self):
        self.btn_procesar.config(state=tk.NORMAL)
        self.progreso.stop()
        self._validar()

if __name__ == "__main__":
    root = tk.Tk()
    LimpiadorProApp(root)
    root.mainloop()