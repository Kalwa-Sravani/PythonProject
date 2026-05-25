import tkinter as tk
from tkinter import ttk


def perform_operation(a, b, op):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        if b == 0:
            raise ZeroDivisionError('Cannot divide by zero.')
        return a / b
    if op == '%':
        if b == 0:
            raise ZeroDivisionError('Cannot modulo by zero.')
        return a % b
    if op in ('**', '^'):
        return a ** b
    raise ValueError(f'Unsupported operation: {op}')


class CalculatorGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Simple Calculator')
        self.resizable(False, False)
        self.create_widgets()

    def create_widgets(self):
        frm = ttk.Frame(self, padding=12)
        frm.grid(row=0, column=0)

        ttk.Label(frm, text='First number:').grid(row=0, column=0, sticky='w')
        self.a_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.a_var, width=20).grid(row=0, column=1)

        ttk.Label(frm, text='Second number:').grid(row=1, column=0, sticky='w')
        self.b_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.b_var, width=20).grid(row=1, column=1)

        ttk.Label(frm, text='Operation:').grid(row=2, column=0, sticky='w')
        self.op_var = tk.StringVar(value='+')
        ops = ['+', '-', '*', '/', '%', '**']
        ttk.Combobox(frm, textvariable=self.op_var, values=ops, state='readonly', width=17).grid(row=2, column=1)

        self.calc_btn = ttk.Button(frm, text='Calculate', command=self.calculate)
        self.calc_btn.grid(row=3, column=0, columnspan=2, pady=(8, 0))

        self.result_var = tk.StringVar()
        ttk.Label(frm, text='Result:').grid(row=4, column=0, sticky='w', pady=(8, 0))
        ttk.Label(frm, textvariable=self.result_var, foreground='blue').grid(row=4, column=1, sticky='w', pady=(8, 0))

        self.bind('<Return>', lambda event: self.calculate())

    def calculate(self):
        try:
            a = float(self.a_var.get())
            b = float(self.b_var.get())
        except ValueError:
            self.result_var.set('Enter valid numbers')
            return

        op = self.op_var.get()
        try:
            result = perform_operation(a, b, op)
        except Exception as exc:
            self.result_var.set(f'Error: {exc}')
        else:
            self.result_var.set(str(result))


def main():
    app = CalculatorGUI()
    app.mainloop()


if __name__ == '__main__':
    main()
