import tkinter as tk


class RopeKnotStepArranger(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rope Knot Step Arranger [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.target_steps = [
            "1. Form Bight",
            "2. Pass Working End",
            "3. Wrap Around Standing Part",
            "4. Draw Tight",
        ]
        self.current_steps = [
            "3. Wrap Around Standing Part",
            "1. Form Bight",
            "4. Draw Tight",
            "2. Pass Working End",
        ]

        self._build_ui()
        self._refresh_board()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Rope Knot Step Arranger Lab",
                 font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header,
                 text="Swap tutorial step cards to arrange them into the correct knot-tying sequence.",
                 font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, padx=20, pady=20)
        panel.pack(fill=tk.BOTH, expand=True)

        self.step_frame = tk.Frame(panel, bg="white")
        self.step_frame.pack(anchor="w", pady=20)

        self.status_lbl = tk.Label(
            panel, text="Status: Click adjacent steps to swap positions.",
            font=("Segoe UI", 10, "bold"), fg="#3B82F6", bg="white"
        )
        self.status_lbl.pack(anchor="w", pady=(20, 0))

        tk.Button(panel, text="Verify Tutorial Order", command=self._verify,
                  bg="#3B82F6", fg="white", font=("Segoe UI", 9, "bold"),
                  relief=tk.FLAT, pady=6, padx=12, cursor="hand2").pack(anchor="w", pady=10)

    def _refresh_board(self):
        for w in self.step_frame.winfo_children():
            w.destroy()

        for i, step in enumerate(self.current_steps):
            btn = tk.Button(
                self.step_frame, text=step, font=("Segoe UI", 10, "bold"),
                bg="#F8FAFC", fg="#1E293B", width=22, pady=12, relief=tk.SOLID, bd=1,
                cursor="hand2", command=lambda idx=i: self._swap(idx)
            )
            btn.pack(side=tk.LEFT, padx=6)

    def _swap(self, idx):
        if idx > 0:
            self.current_steps[idx], self.current_steps[idx - 1] = (
                self.current_steps[idx - 1], self.current_steps[idx]
            )
            self._refresh_board()

    def _verify(self):
        if self.current_steps == self.target_steps:
            self.status_lbl.config(text="🎉 Correct sequence! Tutorial order verified.", fg="#10B981")
        else:
            self.status_lbl.config(text="❌ Incorrect step order. Try adjusting positions.", fg="#EF4444")


if __name__ == "__main__":
    RopeKnotStepArranger().mainloop()
