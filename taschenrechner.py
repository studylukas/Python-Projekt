import tkinter as tk

BG = "#1e1e2e"
BTN_BG = "#a65bc9"
BTN_HOVER = "#45475a"
BTN_OP = "#89b4fa"
BTN_OP_HOVER = "#b4d0ff"
BTN_EQ = "#a6e3a1"
BTN_EQ_HOVER = "#c8f5c4"
BTN_CLR = "#f38ba8"
BTN_CLR_HOVER = "#f5b8c8"
TEXT = "#cdd6f4"
DISPLAY_BG = "#181825"

class Taschenrechner:
    def __init__(self, root):
        self.root = root
        self.root.title("Taschenrechner")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self.ausdruck = ""
        self.var = tk.StringVar(value="0")
        self.verlauf_var = tk.StringVar(value="")

        self._build_ui()

    def _build_ui(self):
        frame = tk.Frame(self.root, bg=BG, padx=16, pady=16)
        frame.pack()

        # Verlaufszeile
        tk.Label(frame, textvariable=self.verlauf_var, bg=DISPLAY_BG, fg="#6c7086",
                 font=("Segoe UI", 13), anchor="e", width=22, height=1
                 ).grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 2))

        # Hauptanzeige
        tk.Label(frame, textvariable=self.var, bg=DISPLAY_BG, fg=TEXT,
                 font=("Segoe UI", 28, "bold"), anchor="e", width=22, height=2
                 ).grid(row=1, column=0, columnspan=4, sticky="ew", pady=(0, 12))

        tasten = [
            ("C",   0, 0, BTN_CLR,  BTN_CLR_HOVER),
            ("⌫",   0, 1, BTN_CLR,  BTN_CLR_HOVER),
            ("%",   0, 2, BTN_OP,   BTN_OP_HOVER),
            ("÷",   0, 3, BTN_OP,   BTN_OP_HOVER),

            ("7",   1, 0, BTN_BG,   BTN_HOVER),
            ("8",   1, 1, BTN_BG,   BTN_HOVER),
            ("9",   1, 2, BTN_BG,   BTN_HOVER),
            ("×",   1, 3, BTN_OP,   BTN_OP_HOVER),

            ("4",   2, 0, BTN_BG,   BTN_HOVER),
            ("5",   2, 1, BTN_BG,   BTN_HOVER),
            ("6",   2, 2, BTN_BG,   BTN_HOVER),
            ("−",   2, 3, BTN_OP,   BTN_OP_HOVER),

            ("1",   3, 0, BTN_BG,   BTN_HOVER),
            ("2",   3, 1, BTN_BG,   BTN_HOVER),
            ("3",   3, 2, BTN_BG,   BTN_HOVER),
            ("+",   3, 3, BTN_OP,   BTN_OP_HOVER),

            ("+/-", 4, 0, BTN_BG,   BTN_HOVER),
            ("0",   4, 1, BTN_BG,   BTN_HOVER),
            (",",   4, 2, BTN_BG,   BTN_HOVER),
            ("=",   4, 3, BTN_EQ,   BTN_EQ_HOVER),
        ]

        for (text, row, col, bg, hover) in tasten:
            self._make_btn(frame, text, row + 2, col, bg, hover)

    def _make_btn(self, parent, text, row, col, bg, hover):
        btn = tk.Label(parent, text=text, bg=bg, fg=TEXT if bg == BTN_BG else "#1e1e2e",
                       font=("Segoe UI", 16, "bold"), width=5, height=2,
                       cursor="hand2", relief="flat")
        btn.grid(row=row, column=col, padx=4, pady=4)
        btn.bind("<Button-1>", lambda e, t=text: self._klick(t))
        btn.bind("<Enter>",    lambda e, b=btn, h=hover: b.config(bg=h))
        btn.bind("<Leave>",    lambda e, b=btn, c=bg:    b.config(bg=c))

    def _klick(self, taste):
        if taste == "C":
            self.ausdruck = ""
            self.var.set("0")
            self.verlauf_var.set("")

        elif taste == "⌫":
            self.ausdruck = self.ausdruck[:-1]
            self.var.set(self.ausdruck if self.ausdruck else "0")

        elif taste == "=":
            try:
                ausdruck = (self.ausdruck
                            .replace(",", ".")
                            .replace("×", "*")
                            .replace("÷", "/")
                            .replace("−", "-"))
                ergebnis = eval(ausdruck)
                ergebnis = int(ergebnis) if isinstance(ergebnis, float) and ergebnis.is_integer() else round(ergebnis, 10)
                self.verlauf_var.set(self.ausdruck + " =")
                self.ausdruck = str(ergebnis).replace(".", ",")
                self.var.set(self.ausdruck)
            except:
                self.var.set("Fehler")
                self.ausdruck = ""

        elif taste == "%":
            try:
                self.ausdruck = str(eval(self.ausdruck.replace(",", ".")) / 100)
                self.ausdruck = self.ausdruck.replace(".", ",")
                self.var.set(self.ausdruck)
            except:
                pass

        elif taste == "+/-":
            try:
                wert = eval(self.ausdruck.replace(",", ".").replace("×", "*").replace("÷", "/").replace("−", "-"))
                self.ausdruck = str(-wert).replace(".", ",")
                self.var.set(self.ausdruck)
            except:
                pass

        else:
            if self.ausdruck == "Fehler":
                self.ausdruck = ""
            self.ausdruck += taste
            self.var.set(self.ausdruck)


if __name__ == "__main__":
    root = tk.Tk()
    Taschenrechner(root)
    root.mainloop()


//Test 