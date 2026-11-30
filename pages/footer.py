import customtkinter as ctk

class Footer(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.footer_lbl = ctk.CTkLabel(self, text="MotoPro / Computer vision-based helmet compliance detection", font=("Inter", 8, "normal"), text_color="#9baac0")
        self.footer_lbl.pack(anchor="w", pady=10, padx=30)
        