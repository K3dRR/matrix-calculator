import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from src.core.matrix_operations import Matrix


class MatrixCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Матричный калькулятор")
        self.root.geometry("1400x800")
        self.root.minsize(1200, 700)

        self.setup_dark_theme()

        self.matrix_a = None
        self.matrix_b = None
        self.history = []

        self.rows_a_var = tk.StringVar(value="3")
        self.cols_a_var = tk.StringVar(value="3")
        self.rows_b_var = tk.StringVar(value="3")
        self.cols_b_var = tk.StringVar(value="3")
        self.square_a_var = tk.BooleanVar(value=True)
        self.square_b_var = tk.BooleanVar(value=True)

        self.scalar_value = tk.StringVar(value="2")
        self.power_value = tk.StringVar(value="2")

        self.create_widgets()

        self.create_matrix_entries('A')
        self.create_matrix_entries('B')

    def setup_dark_theme(self):
        self.bg_color = "#2b2b2b"
        self.fg_color = "#e0e0e0"
        self.frame_bg = "#3c3c3c"
        self.entry_bg = "#4a4a4a"
        self.button_bg = "#5a5a5a"
        self.button_active = "#6a6a6a"
        self.result_bg = "#1e1e1e"
        self.accent_color = "#007acc"
        self.accent_hover = "#0098ff"
        self.gray_text = "#888888"

        self.root.configure(bg=self.bg_color)


        style = ttk.Style()
        style.theme_use('clam')


        style.configure("TFrame", background=self.bg_color)
        style.configure("Dark.TFrame", background=self.frame_bg)


        style.configure("TLabel", background=self.bg_color, foreground=self.fg_color, font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), foreground=self.accent_color)
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), foreground=self.accent_color)
        style.configure("Gray.TLabel", background=self.bg_color, foreground=self.gray_text, font=("Segoe UI", 9))


        style.configure("TButton", background=self.button_bg, foreground=self.fg_color,
                        borderwidth=0, focuscolor="none", font=("Segoe UI", 10),
                        padding=(10, 5))
        style.map("TButton", background=[("active", self.button_active), ("pressed", self.accent_color)])


        style.configure("Accent.TButton", background=self.accent_color, foreground="white",
                        font=("Segoe UI", 10, "bold"), padding=(10, 5))
        style.map("Accent.TButton", background=[("active", self.accent_hover), ("pressed", "#005a9e")])

        style.configure("TEntry", fieldbackground=self.entry_bg, foreground=self.fg_color,
                        borderwidth=1, focuscolor=self.accent_color)


        style.configure("TRadiobutton", background=self.bg_color, foreground=self.fg_color, font=("Segoe UI", 10))
        style.map("TRadiobutton", background=[("active", self.bg_color)])


        style.configure("TCheckbutton", background=self.bg_color, foreground=self.fg_color, font=("Segoe UI", 10))


        style.configure("TLabelframe", background=self.frame_bg, foreground=self.fg_color,
                        bordercolor=self.accent_color)
        style.configure("TLabelframe.Label", background=self.frame_bg, foreground=self.accent_color,
                        font=("Segoe UI", 10, "bold"))


        style.configure("TScrollbar", background=self.frame_bg, troughcolor=self.bg_color, arrowcolor=self.fg_color,
                        width=10)

    def create_widgets(self):
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        top_frame = ttk.Frame(main_container)
        top_frame.pack(fill=tk.X, pady=(0, 15))

        title_label = ttk.Label(top_frame, text="Матричный калькулятор", style="Title.TLabel")
        title_label.pack(side=tk.LEFT, expand=True)

        author_label = ttk.Label(top_frame, text="4.409 Мостович М.С., Каратаев З.И.", style="Gray.TLabel")
        author_label.pack(side=tk.RIGHT)

        content_frame = ttk.Frame(main_container)
        content_frame.pack(fill=tk.BOTH, expand=True)

        self.create_operations_panel(content_frame)


        right_panel = ttk.Frame(content_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))


        matrices_canvas = tk.Canvas(right_panel, bg=self.bg_color, highlightthickness=0)
        matrices_scrollbar = ttk.Scrollbar(right_panel, orient=tk.VERTICAL, command=matrices_canvas.yview)
        matrices_scrollable = ttk.Frame(matrices_canvas)

        matrices_scrollable.bind(
            "<Configure>",
            lambda e: matrices_canvas.configure(scrollregion=matrices_canvas.bbox("all"))
        )

        matrices_canvas.create_window((0, 0), window=matrices_scrollable, anchor="nw")
        matrices_canvas.configure(yscrollcommand=matrices_scrollbar.set)


        self.create_matrix_panel(matrices_scrollable, "МАТРИЦА A", 'A', 0)


        self.create_matrix_panel(matrices_scrollable, "МАТРИЦА B", 'B', 1)

        matrices_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        matrices_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)


        def on_matrices_mousewheel(event):
            matrices_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        matrices_canvas.bind("<MouseWheel>", on_matrices_mousewheel)

        self.create_result_panel(main_container)


        self.create_status_bar(main_container)

    def create_operations_panel(self, parent):

        ops_container = ttk.Frame(parent, width=350)
        ops_container.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        ops_container.pack_propagate(False)


        header = ttk.Label(ops_container, text="ДОСТУПНЫЕ ОПЕРАЦИИ", style="Header.TLabel")
        header.pack(pady=(0, 10))


        canvas_frame = ttk.Frame(ops_container)
        canvas_frame.pack(fill=tk.BOTH, expand=True)


        canvas = tk.Canvas(canvas_frame, bg=self.frame_bg, highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=canvas.yview)


        scrollable_frame = ttk.Frame(canvas)
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )


        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")


        def configure_canvas(event):
            canvas.itemconfig(canvas_window, width=canvas.winfo_width())

        canvas.bind('<Configure>', configure_canvas)

        group1 = ttk.LabelFrame(scrollable_frame, text="Базовые операции", padding="10")
        group1.pack(fill=tk.X, pady=5, padx=5)

        self.op_var = tk.StringVar(value="add")
        operations = [
            ("➕ Сложение (A + B)", "add"),
            ("➖ Вычитание (A - B)", "subtract"),
            ("✖️ Умножение (A × B)", "multiply"),
        ]

        for text, value in operations:
            rb = ttk.Radiobutton(group1, text=text, variable=self.op_var, value=value)
            rb.pack(anchor=tk.W, pady=4)


        group2 = ttk.LabelFrame(scrollable_frame, text="Операции с матрицей A", padding="10")
        group2.pack(fill=tk.X, pady=5, padx=5)

        unary_ops_a = [
            (" Транспонирование A", "transpose_a"),
            (" Определитель A", "det_a"),
            (" Обратная матрица A", "inverse_a"),
            ("⭐ Ранг матрицы A", "rank_a"),
            (" Проверка симметричности A", "symmetric_a"),
        ]

        for text, value in unary_ops_a:
            rb = ttk.Radiobutton(group2, text=text, variable=self.op_var, value=value)
            rb.pack(anchor=tk.W, pady=4)


        group3 = ttk.LabelFrame(scrollable_frame, text="Операции с матрицей B", padding="10")
        group3.pack(fill=tk.X, pady=5, padx=5)

        unary_ops_b = [
            (" Транспонирование B", "transpose_b"),
            (" Определитель B", "det_b"),
            (" Обратная матрица B", "inverse_b"),
            ("⭐ Ранг матрицы B", "rank_b"),
            (" Проверка симметричности B", "symmetric_b"),
        ]

        for text, value in unary_ops_b:
            rb = ttk.Radiobutton(group3, text=text, variable=self.op_var, value=value)
            rb.pack(anchor=tk.W, pady=4)


        group4 = ttk.LabelFrame(scrollable_frame, text="Операции с параметрами", padding="10")
        group4.pack(fill=tk.X, pady=5, padx=5)


        scalar_frame_a = ttk.Frame(group4)
        scalar_frame_a.pack(fill=tk.X, pady=5)

        rb_scalar_a = ttk.Radiobutton(scalar_frame_a, text="Умножить A на", variable=self.op_var, value="scalar_a")
        rb_scalar_a.pack(side=tk.LEFT)

        self.scalar_a_entry = ttk.Entry(scalar_frame_a, textvariable=self.scalar_value, width=8)
        self.scalar_a_entry.pack(side=tk.LEFT, padx=(5, 0))


        scalar_frame_b = ttk.Frame(group4)
        scalar_frame_b.pack(fill=tk.X, pady=5)

        rb_scalar_b = ttk.Radiobutton(scalar_frame_b, text="Умножить B на", variable=self.op_var, value="scalar_b")
        rb_scalar_b.pack(side=tk.LEFT)

        self.scalar_b_entry = ttk.Entry(scalar_frame_b, textvariable=self.scalar_value, width=8)
        self.scalar_b_entry.pack(side=tk.LEFT, padx=(5, 0))


        power_frame_a = ttk.Frame(group4)
        power_frame_a.pack(fill=tk.X, pady=5)

        rb_power_a = ttk.Radiobutton(power_frame_a, text="A в степени", variable=self.op_var, value="power_a")
        rb_power_a.pack(side=tk.LEFT)

        self.power_a_entry = ttk.Entry(power_frame_a, textvariable=self.power_value, width=8)
        self.power_a_entry.pack(side=tk.LEFT, padx=(5, 0))


        power_frame_b = ttk.Frame(group4)
        power_frame_b.pack(fill=tk.X, pady=5)

        rb_power_b = ttk.Radiobutton(power_frame_b, text="B в степени", variable=self.op_var, value="power_b")
        rb_power_b.pack(side=tk.LEFT)

        self.power_b_entry = ttk.Entry(power_frame_b, textvariable=self.power_value, width=8)
        self.power_b_entry.pack(side=tk.LEFT, padx=(5, 0))


        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        def on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


        canvas.bind("<MouseWheel>", on_mousewheel)
        scrollable_frame.bind("<MouseWheel>", on_mousewheel)


        def bind_mousewheel(widget):
            widget.bind("<MouseWheel>", on_mousewheel)
            for child in widget.winfo_children():
                bind_mousewheel(child)

        bind_mousewheel(scrollable_frame)

    def create_matrix_panel(self, parent, title, matrix_id, side_index):
        panel = ttk.LabelFrame(parent, text=title, padding="10")
        panel.pack(fill=tk.BOTH, expand=True, pady=(0, 10 if side_index == 0 else 0))

        size_frame = ttk.Frame(panel)
        size_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(size_frame, text="Размер:").pack(side=tk.LEFT)

        if matrix_id == 'A':
            rows_var = self.rows_a_var
            cols_var = self.cols_a_var
            square_var = self.square_a_var
        else:
            rows_var = self.rows_b_var
            cols_var = self.cols_b_var
            square_var = self.square_b_var


        ttk.Label(size_frame, text="строк:").pack(side=tk.LEFT, padx=(5, 2))
        rows_spin = ttk.Spinbox(size_frame, from_=1, to=10, textvariable=rows_var, width=5)
        rows_spin.pack(side=tk.LEFT)
        rows_spin.bind('<ButtonRelease-1>', lambda e, m=matrix_id: self.on_size_change(m))


        ttk.Label(size_frame, text="столбцов:").pack(side=tk.LEFT, padx=(5, 2))
        cols_spin = ttk.Spinbox(size_frame, from_=1, to=10, textvariable=cols_var, width=5)
        cols_spin.pack(side=tk.LEFT)
        cols_spin.bind('<ButtonRelease-1>', lambda e, m=matrix_id: self.on_size_change(m))


        square_check = ttk.Checkbutton(size_frame, text="Квадратная", variable=square_var,
                                       command=lambda m=matrix_id: self.on_square_toggle(m))
        square_check.pack(side=tk.LEFT, padx=(10, 0))


        btn_frame = ttk.Frame(panel)
        btn_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Button(btn_frame, text="Загрузить из файла",
                   command=lambda m=matrix_id: self.load_from_file(m)).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Пример",
                   command=lambda m=matrix_id: self.set_example(m)).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Очистить",
                   command=lambda m=matrix_id: self.clear_matrix_entries(m)).pack(side=tk.LEFT, padx=2)


        entries_container = ttk.Frame(panel)
        entries_container.pack(fill=tk.BOTH, expand=True)


        entries_frame = ttk.Frame(entries_container)
        entries_frame.pack(expand=True)


        if matrix_id == 'A':
            self.matrix_a_frame = entries_frame
            self.matrix_a_entries = []
        else:
            self.matrix_b_frame = entries_frame
            self.matrix_b_entries = []

    def on_size_change(self, matrix_id):
        if matrix_id == 'A':
            if self.square_a_var.get():
                self.cols_a_var.set(self.rows_a_var.get())
        else:
            if self.square_b_var.get():
                self.cols_b_var.set(self.rows_b_var.get())

        self.create_matrix_entries(matrix_id)

    def on_square_toggle(self, matrix_id):
        if matrix_id == 'A':
            if self.square_a_var.get():
                self.cols_a_var.set(self.rows_a_var.get())
        else:
            if self.square_b_var.get():
                self.cols_b_var.set(self.rows_b_var.get())

        self.create_matrix_entries(matrix_id)

    def create_matrix_entries(self, matrix_id):
        if matrix_id == 'A':
            rows = int(self.rows_a_var.get())
            cols = int(self.cols_a_var.get())
            frame = self.matrix_a_frame
            entries = self.matrix_a_entries
        else:
            rows = int(self.rows_b_var.get())
            cols = int(self.cols_b_var.get())
            frame = self.matrix_b_frame
            entries = self.matrix_b_entries


        for widget in frame.winfo_children():
            widget.destroy()
        entries.clear()


        for i in range(rows):
            row_entries = []
            for j in range(cols):
                entry = tk.Entry(frame, width=8, font=("Courier", 11, "bold"),
                                 bg=self.entry_bg, fg=self.fg_color,
                                 insertbackground=self.fg_color,
                                 relief=tk.FLAT, borderwidth=1,
                                 justify='center')
                entry.grid(row=i, column=j, padx=2, pady=2, ipady=5)
                entry.insert(0, "0")
                row_entries.append(entry)
            entries.append(row_entries)


        frame.update_idletasks()

    def get_matrix_from_entries(self, matrix_id):
        if matrix_id == 'A':
            rows = int(self.rows_a_var.get())
            cols = int(self.cols_a_var.get())
            entries = self.matrix_a_entries
        else:
            rows = int(self.rows_b_var.get())
            cols = int(self.cols_b_var.get())
            entries = self.matrix_b_entries

        data = []
        for i in range(rows):
            row = []
            for j in range(cols):
                try:
                    value = float(entries[i][j].get())
                    row.append(value)
                except ValueError:
                    raise ValueError(f"Ошибка в ячейке [{i + 1},{j + 1}]: введите число")
            data.append(row)

        return Matrix(data)

    def clear_matrix_entries(self, matrix_id):
        if matrix_id == 'A':
            entries = self.matrix_a_entries
        else:
            entries = self.matrix_b_entries

        for row in entries:
            for entry in row:
                entry.delete(0, tk.END)
                entry.insert(0, "0")

    def set_example(self, matrix_id):
        if matrix_id == 'A':
            example = [[2, 1], [1, 2]]
            self.rows_a_var.set("2")
            self.cols_a_var.set("2")
            self.create_matrix_entries('A')
            entries = self.matrix_a_entries
        else:
            example = [[3, 0], [0, 3]]
            self.rows_b_var.set("2")
            self.cols_b_var.set("2")
            self.create_matrix_entries('B')
            entries = self.matrix_b_entries

        for i, row in enumerate(example):
            for j, val in enumerate(row):
                entries[i][j].delete(0, tk.END)
                entries[i][j].insert(0, str(val))

    def load_from_file(self, matrix_id):
        filename = filedialog.askopenfilename(
            title=f"Выберите файл для матрицы {matrix_id}",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )

        if filename:
            try:
                with open(filename, 'r') as f:
                    lines = f.readlines()

                data = []
                for line in lines:
                    if line.strip():
                        row = [float(x) for x in line.strip().split()]
                        data.append(row)

                if not data:
                    raise ValueError("Файл пуст")

                rows = len(data)
                cols = len(data[0])

                if matrix_id == 'A':
                    self.rows_a_var.set(str(rows))
                    self.cols_a_var.set(str(cols))
                    self.create_matrix_entries('A')
                    entries = self.matrix_a_entries
                else:
                    self.rows_b_var.set(str(rows))
                    self.cols_b_var.set(str(cols))
                    self.create_matrix_entries('B')
                    entries = self.matrix_b_entries

                for i in range(rows):
                    for j in range(cols):
                        entries[i][j].delete(0, tk.END)
                        entries[i][j].insert(0, str(data[i][j]))

                self.status_var.set(f"Матрица {matrix_id} загружена из {filename}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить файл:\n{str(e)}")

    def create_result_panel(self, parent):
        result_frame = ttk.LabelFrame(parent, text="РЕЗУЛЬТАТ", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))


        top_panel = ttk.Frame(result_frame)
        top_panel.pack(fill=tk.X, pady=(0, 10))


        left_buttons = ttk.Frame(top_panel)
        left_buttons.pack(side=tk.LEFT)

        ttk.Button(left_buttons, text="💾 Сохранить результат",
                   command=self.save_result).pack(side=tk.LEFT, padx=2)
        ttk.Button(left_buttons, text="📋 Копировать в буфер",
                   command=self.copy_result).pack(side=tk.LEFT, padx=2)
        ttk.Button(left_buttons, text="📜 История операций",
                   command=self.show_history).pack(side=tk.LEFT, padx=2)


        right_buttons = ttk.Frame(top_panel)
        right_buttons.pack(side=tk.RIGHT)


        clear_btn = ttk.Button(right_buttons, text="Очистить всё", command=self.clear_all, width=12)
        clear_btn.pack(side=tk.RIGHT, padx=2)

        calc_btn = ttk.Button(right_buttons, text="ВЫЧИСЛИТЬ", style="Accent.TButton",
                              command=self.calculate, width=12)
        calc_btn.pack(side=tk.RIGHT, padx=2)


        text_container = ttk.Frame(result_frame)
        text_container.pack(fill=tk.BOTH, expand=True)


        self.text_result = tk.Text(text_container, height=12, font=("Courier", 10),
                                   bg=self.result_bg, fg=self.fg_color,
                                   relief=tk.FLAT, borderwidth=0,
                                   wrap=tk.NONE)
        self.text_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


        scroll_y = ttk.Scrollbar(text_container, orient=tk.VERTICAL, command=self.text_result.yview)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)


        scroll_x = ttk.Scrollbar(result_frame, orient=tk.HORIZONTAL, command=self.text_result.xview)
        scroll_x.pack(fill=tk.X)

        self.text_result.config(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    def create_status_bar(self, parent):
        self.status_var = tk.StringVar(value="Готов к работе")
        status_bar = ttk.Label(parent, textvariable=self.status_var, relief=tk.SUNKEN,
                               anchor=tk.W, padding=(5, 2))
        status_bar.pack(fill=tk.X, pady=(10, 0))

    def format_matrix_for_display(self, matrix):
        if not matrix.data:
            return ""


        col_widths = []
        for j in range(matrix.cols):
            max_width = 0
            for i in range(matrix.rows):
                val = matrix.data[i][j]
                if isinstance(val, float):
                    if val == int(val):
                        text = f"{int(val):d}"
                    else:
                        text = f"{val:.4f}"
                else:
                    text = str(val)
                max_width = max(max_width, len(text))
            col_widths.append(max_width + 2)


        result = []
        for i in range(matrix.rows):
            row_str = ""
            for j in range(matrix.cols):
                val = matrix.data[i][j]
                if isinstance(val, float):
                    if val == int(val):
                        text = f"{int(val):d}"
                    else:
                        text = f"{val:.4f}"
                else:
                    text = str(val)
                row_str += f"| {text:>{col_widths[j] - 1}} "
            row_str += "|"
            result.append(row_str)


        separator = "+" + "+".join("-" * (width + 1) for width in col_widths) + "+"


        formatted = [separator]
        for i, row in enumerate(result):
            formatted.append(row)
            if i < matrix.rows - 1:
                formatted.append(separator)
        formatted.append(separator)

        return "\n".join(formatted)

    def format_matrix_for_file(self, matrix):
        if not matrix.data:
            return ""


        col_widths = []
        for j in range(matrix.cols):
            max_width = 0
            for i in range(matrix.rows):
                val = matrix.data[i][j]
                text = f"{val:.4f}" if isinstance(val, float) and val != int(
                    val) else f"{int(val) if isinstance(val, float) else val:d}"
                max_width = max(max_width, len(text))
            col_widths.append(max_width + 2)


        lines = []
        for i in range(matrix.rows):
            row_str = ""
            for j in range(matrix.cols):
                val = matrix.data[i][j]
                if isinstance(val, float):
                    if val == int(val):
                        text = f"{int(val):d}"
                    else:
                        text = f"{val:.4f}"
                else:
                    text = str(val)
                row_str += text.rjust(col_widths[j]) + "  "
            lines.append(row_str.rstrip())

        return "\n".join(lines)

    def copy_result(self):
        result_text = self.text_result.get("1.0", tk.END).strip()
        if result_text:
            self.root.clipboard_clear()
            self.root.clipboard_append(result_text)
            self.status_var.set("Результат скопирован в буфер обмена")
        else:
            messagebox.showwarning("Предупреждение", "Нет результата для копирования")

    def save_result(self):
        result_text = self.text_result.get("1.0", tk.END).strip()
        if not result_text:
            messagebox.showwarning("Предупреждение", "Нет результата для сохранения")
            return


        lines = result_text.split('\n')
        clean_numbers = []

        for line in lines:
            line = line.replace('┌', '').replace('┐', '').replace('└', '').replace('┘', '')
            line = line.replace('│', '').replace('-', '').replace('+', '').replace('|', '')
            line = line.strip()

            if line:
                numbers = line.split()
                if numbers:
                    clean_numbers.append(' '.join(numbers))

        if not clean_numbers:
            messagebox.showwarning("Предупреждение", "Не удалось извлечь числа из результата")
            return

        filename = filedialog.asksaveasfilename(
            title="Сохранить результат",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv")]
        )

        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(clean_numbers))
                self.status_var.set(f"Результат сохранён в {filename}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{str(e)}")

    def add_to_history(self, operation, matrix_a_data, matrix_b_data, result_data):
        history_entry = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'operation': operation,
            'matrix_a': matrix_a_data,
            'matrix_b': matrix_b_data,
            'result': result_data
        }
        self.history.append(history_entry)

        if len(self.history) > 30:
            self.history.pop(0)

        self.status_var.set(f"Операция '{operation}' добавлена в историю")

    def show_history(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("История операций")
        history_window.geometry("900x600")
        history_window.configure(bg=self.bg_color)

        main_frame = ttk.Frame(history_window)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        history_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set,
                                     font=("Courier", 10), bg=self.entry_bg, fg=self.fg_color)
        history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=history_listbox.yview)

        for entry in reversed(self.history):
            display_text = f"{entry['timestamp']} - {entry['operation']}"
            history_listbox.insert(tk.END, display_text)

        ttk.Label(main_frame, text="Детали операции:", font=("Segoe UI", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))

        history_details = tk.Text(main_frame, height=10, font=("Courier", 9),
                                  bg=self.result_bg, fg=self.fg_color)
        history_details.pack(fill=tk.BOTH, expand=True)

        def on_select(event):
            selection = history_listbox.curselection()
            if not selection:
                return

            index = len(self.history) - 1 - selection[0]
            entry = self.history[index]

            details = f"Время: {entry['timestamp']}\n"
            details += f"Операция: {entry['operation']}\n\n"

            if entry['matrix_a']:
                details += "Матрица A:\n"
                for row in entry['matrix_a']:
                    details += "  " + "  ".join(f"{x:8.2f}" for x in row) + "\n"

            if entry['matrix_b']:
                details += "\nМатрица B:\n"
                for row in entry['matrix_b']:
                    details += "  " + "  ".join(f"{x:8.2f}" for x in row) + "\n"

            details += "\nРезультат:\n"
            for row in entry['result']:
                details += "  " + "  ".join(f"{x:8.2f}" for x in row) + "\n"

            history_details.delete("1.0", tk.END)
            history_details.insert("1.0", details)

        history_listbox.bind('<<ListboxSelect>>', on_select)

        def clear_history():
            self.history.clear()
            history_listbox.delete(0, tk.END)
            history_details.delete("1.0", tk.END)

        ttk.Button(main_frame, text="Очистить историю", command=clear_history).pack(pady=10)

    def clear_all(self):
        self.clear_matrix_entries('A')
        self.clear_matrix_entries('B')
        self.text_result.delete("1.0", tk.END)
        self.status_var.set("Всё очищено")

    def calculate(self):
        try:
            op = self.op_var.get()

            self.text_result.delete("1.0", tk.END)

            A = self.get_matrix_from_entries('A')
            B = self.get_matrix_from_entries('B')

            if op == 'add':
                result = Matrix.add(A, B)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Сложение", A.data, B.data, result.data)

            elif op == 'subtract':
                result = Matrix.subtract(A, B)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Вычитание", A.data, B.data, result.data)

            elif op == 'multiply':
                result = Matrix.multiply(A, B)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Умножение", A.data, B.data, result.data)

            elif op == 'transpose_a':
                result = Matrix.transpose(A)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Транспонирование A", A.data, None, result.data)

            elif op == 'det_a':
                det = Matrix.determinant(A)
                self.text_result.insert("1.0", f"Определитель матрицы A:\n\n{det:.6f}")
                self.add_to_history("Определитель A", A.data, None, [[det]])

            elif op == 'inverse_a':
                result = Matrix.inverse(A)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Обратная матрица A", A.data, None, result.data)

            elif op == 'rank_a':
                rank = Matrix.rank(A)
                self.text_result.insert("1.0", f"Ранг матрицы A:\n\n{rank}")
                self.add_to_history("Ранг A", A.data, None, [[rank]])

            elif op == 'symmetric_a':
                is_sym = Matrix.is_symmetric(A)
                self.text_result.insert("1.0", f"Матрица A {'симметрична' if is_sym else 'не симметрична'}")
                self.add_to_history("Проверка симметричности A", A.data, None, [[1 if is_sym else 0]])

            elif op == 'transpose_b':
                result = Matrix.transpose(B)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Транспонирование B", None, B.data, result.data)

            elif op == 'det_b':
                det = Matrix.determinant(B)
                self.text_result.insert("1.0", f"Определитель матрицы B:\n\n{det:.6f}")
                self.add_to_history("Определитель B", None, B.data, [[det]])

            elif op == 'inverse_b':
                result = Matrix.inverse(B)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history("Обратная матрица B", None, B.data, result.data)

            elif op == 'rank_b':
                rank = Matrix.rank(B)
                self.text_result.insert("1.0", f"Ранг матрицы B:\n\n{rank}")
                self.add_to_history("Ранг B", None, B.data, [[rank]])

            elif op == 'symmetric_b':
                is_sym = Matrix.is_symmetric(B)
                self.text_result.insert("1.0", f"Матрица B {'симметрична' if is_sym else 'не симметрична'}")
                self.add_to_history("Проверка симметричности B", None, B.data, [[1 if is_sym else 0]])

            elif op == 'scalar_a':
                scalar = float(self.scalar_a_entry.get())
                result = Matrix.scalar_multiply(A, scalar)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history(f"Умножение A на {scalar}", A.data, None, result.data)

            elif op == 'scalar_b':
                scalar = float(self.scalar_b_entry.get())
                result = Matrix.scalar_multiply(B, scalar)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history(f"Умножение B на {scalar}", None, B.data, result.data)

            elif op == 'power_a':
                power = int(self.power_a_entry.get())
                result = Matrix.power(A, power)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history(f"A^{power}", A.data, None, result.data)

            elif op == 'power_b':
                power = int(self.power_b_entry.get())
                result = Matrix.power(B, power)
                self.text_result.insert("1.0", self.format_matrix_for_display(result))
                self.add_to_history(f"B^{power}", None, B.data, result.data)

            self.status_var.set("Вычисление выполнено успешно")

        except ValueError as e:
            messagebox.showerror("Ошибка ввода", str(e))
            self.status_var.set(f"Ошибка: {str(e)}")
        except Exception as e:
            messagebox.showerror("Ошибка вычисления", str(e))
            self.status_var.set(f"Ошибка: {str(e)}")