"""
Proyecto Final - Sistema Operativo Educativo
David Arturo Ruiz Chanchi
"""

import os
import shutil
import platform
import getpass
import subprocess
import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog


try:
    import psutil
except ImportError:
    psutil = None


class EducationalOS:
    """
    Clase principal del sistema operativo educativo.
    Contiene el menú principal y los métodos para abrir cada módulo.
    """

    def __init__(self, root):
        """
        Inicializa la ventana principal de la aplicación.
        """

        self.root = root
        self.root.title("Educational Operating System")
        self.root.geometry("520x520")
        self.root.resizable(False, False)

        # Colores generales de la interfaz
        self.bg_color = "#d9d9d9"
        self.button_color = "#006064"
        self.button_text = "white"
        self.title_color = "#222222"

        self.root.configure(bg=self.bg_color)

        self.create_main_menu()

    def create_main_menu(self):
        """
        Crea el menú principal con las cuatro opciones del sistema.
        """

        title = tk.Label(
            self.root,
            text="Main Menu",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg=self.title_color
        )
        title.pack(pady=55)

        tk.Button(
            self.root,
            text="File Explorer",
            width=25,
            height=2,
            bg=self.button_color,
            fg=self.button_text,
            command=self.open_file_explorer
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Process Manager",
            width=25,
            height=2,
            bg=self.button_color,
            fg=self.button_text,
            command=self.open_process_manager
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Shell Terminal",
            width=25,
            height=2,
            bg=self.button_color,
            fg=self.button_text,
            command=self.open_shell_terminal
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="System Info",
            width=25,
            height=2,
            bg=self.button_color,
            fg=self.button_text,
            command=self.open_system_info
        ).pack(pady=10)

    def open_file_explorer(self):
        """
        Abre una ventana que permite visualizar, cambiar, crear y eliminar
        archivos o carpetas del sistema.
        """

        explorer_window = tk.Toplevel(self.root)
        explorer_window.title("File Explorer")
        explorer_window.geometry("750x460")
        explorer_window.configure(bg=self.bg_color)
        explorer_window.resizable(False, False)

        current_path = tk.StringVar()
        current_path.set(os.getcwd())

        tk.Label(
            explorer_window,
            text="File Explorer",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.title_color
        ).pack(pady=10)

        tk.Label(
            explorer_window,
            textvariable=current_path,
            font=("Arial", 9),
            bg=self.bg_color,
            fg="#333333"
        ).pack(pady=5)

        listbox = tk.Listbox(
            explorer_window,
            width=90,
            height=15,
            font=("Consolas", 10)
        )
        listbox.pack(pady=10)

        def list_files():
            """
            Lista archivos y carpetas de la ruta actual.
            """

            listbox.delete(0, tk.END)

            try:
                items = os.listdir(current_path.get())

                if not items:
                    listbox.insert(tk.END, "La carpeta está vacía.")
                    return

                for item in items:
                    full_path = os.path.join(current_path.get(), item)

                    if os.path.isdir(full_path):
                        listbox.insert(tk.END, f"[CARPETA] {item}")
                    else:
                        listbox.insert(tk.END, f"[ARCHIVO] {item}")

            except PermissionError:
                messagebox.showerror("Error", "No tienes permisos para acceder a esta carpeta.")
            except FileNotFoundError:
                messagebox.showerror("Error", "La ruta no existe.")
            except Exception as error:
                messagebox.showerror("Error", f"Ocurrió un error: {error}")

        def get_selected_item():
            """
            Obtiene el elemento seleccionado del Listbox.
            """

            try:
                selected = listbox.get(listbox.curselection())

                if selected == "La carpeta está vacía.":
                    return None

                selected = selected.replace("[CARPETA] ", "")
                selected = selected.replace("[ARCHIVO] ", "")

                return selected

            except tk.TclError:
                messagebox.showwarning("Advertencia", "Selecciona un elemento primero.")
                return None

        def open_folder():
            """
            Abre una carpeta seleccionada.
            """

            selected = get_selected_item()

            if selected is None:
                return

            new_path = os.path.join(current_path.get(), selected)

            if os.path.isdir(new_path):
                current_path.set(new_path)
                list_files()
            else:
                messagebox.showinfo("Información", "El elemento seleccionado no es una carpeta.")

        def go_back():
            """
            Regresa a la carpeta anterior.
            """

            parent_path = os.path.dirname(current_path.get())

            if parent_path and parent_path != current_path.get():
                current_path.set(parent_path)
                list_files()

        def change_folder():
            """
            Cambia la carpeta actual usando el explorador del sistema.
            """

            selected_folder = filedialog.askdirectory()

            if selected_folder:
                current_path.set(selected_folder)
                list_files()

        def create_item():
            """
            Crea un archivo o una carpeta en la ruta actual.
            """

            item_type = simpledialog.askstring(
                "Crear",
                "Escribe 'archivo' para crear un archivo o 'carpeta' para crear una carpeta:"
            )

            if not item_type:
                return

            item_type = item_type.lower().strip()

            name = simpledialog.askstring("Nombre", "Escribe el nombre del elemento:")

            if not name:
                return

            new_item_path = os.path.join(current_path.get(), name)

            try:
                if item_type == "archivo":
                    with open(new_item_path, "w", encoding="utf-8") as file:
                        file.write("")
                    messagebox.showinfo("Éxito", "Archivo creado correctamente.")

                elif item_type == "carpeta":
                    os.mkdir(new_item_path)
                    messagebox.showinfo("Éxito", "Carpeta creada correctamente.")

                else:
                    messagebox.showwarning("Advertencia", "Debes escribir 'archivo' o 'carpeta'.")
                    return

                list_files()

            except FileExistsError:
                messagebox.showerror("Error", "Ya existe un elemento con ese nombre.")
            except Exception as error:
                messagebox.showerror("Error", f"No se pudo crear el elemento: {error}")

        def delete_item():
            """
            Elimina el archivo o carpeta seleccionada.
            """

            selected = get_selected_item()

            if selected is None:
                return

            item_path = os.path.join(current_path.get(), selected)

            confirm = messagebox.askyesno(
                "Confirmar eliminación",
                f"¿Seguro que deseas eliminar '{selected}'?"
            )

            if not confirm:
                return

            try:
                if os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                else:
                    os.remove(item_path)

                messagebox.showinfo("Éxito", "Elemento eliminado correctamente.")
                list_files()

            except Exception as error:
                messagebox.showerror("Error", f"No se pudo eliminar el elemento: {error}")

        button_frame = tk.Frame(explorer_window, bg=self.bg_color)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="← Back", width=15, bg=self.button_color, fg=self.button_text, command=go_back).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="List Files", width=15, bg=self.button_color, fg=self.button_text, command=list_files).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(button_frame, text="Open Folder", width=15, bg=self.button_color, fg=self.button_text, command=open_folder).grid(row=0, column=2, padx=5, pady=5)
        tk.Button(button_frame, text="Create", width=15, bg=self.button_color, fg=self.button_text, command=create_item).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Change Folder", width=15, bg=self.button_color, fg=self.button_text, command=change_folder).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(button_frame, text="Delete", width=15, bg=self.button_color, fg=self.button_text, command=delete_item).grid(row=1, column=2, padx=5, pady=5)

        list_files()

    def open_process_manager(self):
        """
        Abre una ventana para listar procesos activos y terminar procesos seleccionados.
        """

        if psutil is None:
            messagebox.showerror(
                "Falta dependencia",
                "Debes instalar psutil con el comando:\n\npip install psutil"
            )
            return

        process_window = tk.Toplevel(self.root)
        process_window.title("Process Manager")
        process_window.geometry("760x460")
        process_window.configure(bg=self.bg_color)
        process_window.resizable(False, False)

        tk.Label(
            process_window,
            text="Process Manager",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.title_color
        ).pack(pady=10)

        process_listbox = tk.Listbox(
            process_window,
            width=95,
            height=17,
            font=("Consolas", 9)
        )
        process_listbox.pack(pady=10)

        def list_processes():
            """
            Lista procesos activos con PID, nombre, CPU y memoria.
            """

            process_listbox.delete(0, tk.END)

            for process in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
                try:
                    pid = process.info["pid"]
                    name = process.info["name"]
                    cpu = process.info["cpu_percent"]
                    memory = process.info["memory_percent"]

                    process_listbox.insert(
                        tk.END,
                        f"PID: {pid:<8} | {name:<30} | CPU: {cpu:<5}% | MEM: {memory:.2f}%"
                    )

                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue

        def terminate_process():
            """
            Termina el proceso seleccionado usando su PID.
            """

            try:
                selected = process_listbox.get(process_listbox.curselection())
                pid_text = selected.split("|")[0].replace("PID:", "").strip()
                pid = int(pid_text)

                confirm = messagebox.askyesno(
                    "Confirmar",
                    f"¿Seguro que deseas terminar el proceso con PID {pid}?"
                )

                if not confirm:
                    return

                process = psutil.Process(pid)
                process.terminate()

                messagebox.showinfo("Éxito", "Proceso terminado correctamente.")
                list_processes()

            except tk.TclError:
                messagebox.showwarning("Advertencia", "Selecciona un proceso primero.")
            except psutil.AccessDenied:
                messagebox.showerror("Error", "No tienes permisos para terminar este proceso.")
            except psutil.NoSuchProcess:
                messagebox.showerror("Error", "El proceso ya no existe.")
            except Exception as error:
                messagebox.showerror("Error", f"No se pudo terminar el proceso: {error}")

        button_frame = tk.Frame(process_window, bg=self.bg_color)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="List Processes",
            width=18,
            bg=self.button_color,
            fg=self.button_text,
            command=list_processes
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Terminate Process",
            width=18,
            bg=self.button_color,
            fg=self.button_text,
            command=terminate_process
        ).grid(row=0, column=1, padx=10)

        list_processes()

    def open_shell_terminal(self):
        """
        Abre una terminal gráfica básica que permite ejecutar comandos del sistema.
        """

        terminal_window = tk.Toplevel(self.root)
        terminal_window.title("Shell Terminal")
        terminal_window.geometry("760x520")
        terminal_window.configure(bg=self.bg_color)
        terminal_window.resizable(False, False)

        tk.Label(
            terminal_window,
            text="Shell Terminal",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.title_color
        ).pack(pady=10)

        output_text = tk.Text(
            terminal_window,
            width=90,
            height=20,
            bg="black",
            fg="white",
            font=("Consolas", 10)
        )
        output_text.pack(pady=10)

        command_frame = tk.Frame(terminal_window, bg=self.bg_color)
        command_frame.pack(pady=5)

        tk.Label(
            command_frame,
            text="Command:",
            bg=self.bg_color,
            fg=self.title_color
        ).grid(row=0, column=0, padx=5)

        command_entry = tk.Entry(command_frame, width=65)
        command_entry.grid(row=0, column=1, padx=5)

        def execute_command():
            """
            Ejecuta el comando escrito por el usuario y muestra su salida.
            """

            command = command_entry.get().strip()

            if not command:
                messagebox.showwarning("Advertencia", "Escribe un comando primero.")
                return

            output_text.insert(tk.END, f"\n> {command}\n")

            try:
                result = subprocess.run(
                    command,
                    shell=True,
                    capture_output=True,
                    text=True
                )

                if result.stdout:
                    output_text.insert(tk.END, result.stdout)

                if result.stderr:
                    output_text.insert(tk.END, result.stderr)

                output_text.insert(tk.END, f"\nReturn code: {result.returncode}\n")
                output_text.insert(tk.END, "-" * 70 + "\n")

            except Exception as error:
                output_text.insert(tk.END, f"Error ejecutando comando: {error}\n")

            command_entry.delete(0, tk.END)

        def load_script():
            """
            Carga y muestra el contenido de un archivo de texto o script.
            """

            file_path = filedialog.askopenfilename(
                title="Seleccionar script",
                filetypes=[
                    ("Archivos de texto", "*.txt"),
                    ("Archivos Python", "*.py"),
                    ("Todos los archivos", "*.*")
                ]
            )

            if not file_path:
                return

            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    content = file.read()

                output_text.insert(tk.END, f"\n--- Script cargado: {file_path} ---\n")
                output_text.insert(tk.END, content)
                output_text.insert(tk.END, "\n" + "-" * 70 + "\n")

            except Exception as error:
                messagebox.showerror("Error", f"No se pudo cargar el archivo: {error}")

        def clear_terminal():
            """
            Limpia el área de salida de la terminal.
            """

            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, "Welcome to Shell Terminal\n")
            output_text.insert(tk.END, "=" * 70 + "\n")

        button_frame = tk.Frame(terminal_window, bg=self.bg_color)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Execute", width=15, bg=self.button_color, fg=self.button_text, command=execute_command).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Load Script", width=15, bg=self.button_color, fg=self.button_text, command=load_script).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Clear", width=15, bg=self.button_color, fg=self.button_text, command=clear_terminal).grid(row=0, column=2, padx=5)

        clear_terminal()

    def open_system_info(self):
        """
        Abre una ventana que muestra información del usuario, disco y plataforma.
        """

        info_window = tk.Toplevel(self.root)
        info_window.title("System Information")
        info_window.geometry("720x460")
        info_window.configure(bg=self.bg_color)
        info_window.resizable(False, False)

        tk.Label(
            info_window,
            text="System Information",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.title_color
        ).pack(pady=10)

        info_text = tk.Text(
            info_window,
            width=85,
            height=18,
            font=("Consolas", 10)
        )
        info_text.pack(pady=10)

        def clear_text():
            """
            Limpia el cuadro de información.
            """

            info_text.delete("1.0", tk.END)

        def show_user_info():
            """
            Muestra información del usuario actual.
            """

            clear_text()
            info_text.insert(tk.END, "USER INFORMATION\n")
            info_text.insert(tk.END, "=" * 60 + "\n")
            info_text.insert(tk.END, f"Usuario actual: {getpass.getuser()}\n")
            info_text.insert(tk.END, f"Carpeta actual: {os.getcwd()}\n")
            info_text.insert(tk.END, f"Carpeta personal: {os.path.expanduser('~')}\n")

        def show_disk_space():
            """
            Muestra información del espacio en disco.
            """

            clear_text()
            total, used, free = shutil.disk_usage(os.getcwd())

            gb = 1024 ** 3

            info_text.insert(tk.END, "DISK SPACE\n")
            info_text.insert(tk.END, "=" * 60 + "\n")
            info_text.insert(tk.END, f"Espacio total: {total / gb:.2f} GB\n")
            info_text.insert(tk.END, f"Espacio usado : {used / gb:.2f} GB\n")
            info_text.insert(tk.END, f"Espacio libre : {free / gb:.2f} GB\n")

        def show_platform_info():
            """
            Muestra información de la plataforma y Python.
            """

            clear_text()
            info_text.insert(tk.END, "PLATFORM INFORMATION\n")
            info_text.insert(tk.END, "=" * 60 + "\n")
            info_text.insert(tk.END, f"Sistema operativo: {platform.system()}\n")
            info_text.insert(tk.END, f"Versión del sistema: {platform.version()}\n")
            info_text.insert(tk.END, f"Arquitectura: {platform.architecture()[0]}\n")
            info_text.insert(tk.END, f"Procesador: {platform.processor()}\n")
            info_text.insert(tk.END, f"Versión de Python: {platform.python_version()}\n")

            if psutil is not None:
                info_text.insert(tk.END, f"Núcleos CPU: {psutil.cpu_count(logical=True)}\n")
                info_text.insert(tk.END, f"Uso actual CPU: {psutil.cpu_percent()}%\n")

                memory = psutil.virtual_memory()
                info_text.insert(tk.END, f"Memoria RAM total: {memory.total / (1024 ** 3):.2f} GB\n")
                info_text.insert(tk.END, f"Memoria RAM usada: {memory.percent}%\n")
            else:
                info_text.insert(tk.END, "\nNota: instala psutil para ver CPU y RAM.\n")

        button_frame = tk.Frame(info_window, bg=self.bg_color)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="User Info", width=15, bg=self.button_color, fg=self.button_text, command=show_user_info).grid(row=0, column=0, padx=8)
        tk.Button(button_frame, text="Disk Space", width=15, bg=self.button_color, fg=self.button_text, command=show_disk_space).grid(row=0, column=1, padx=8)
        tk.Button(button_frame, text="Platform Info", width=15, bg=self.button_color, fg=self.button_text, command=show_platform_info).grid(row=0, column=2, padx=8)

        info_text.insert(tk.END, "Welcome to System Information\n")
        info_text.insert(tk.END, "Select a button to view information\n")
        info_text.insert(tk.END, "=" * 60 + "\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = EducationalOS(root)
    root.mainloop()