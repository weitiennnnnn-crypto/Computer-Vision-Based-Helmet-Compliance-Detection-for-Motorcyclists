import customtkinter as ctk
from PIL import Image 
from config import LOCK_LOGO_PATH

class LoginPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.inter_medium_18_font = ctk.CTkFont(family="Inter_18pt-Medium", size=18)
        self.inter_regular_12_font = ctk.CTkFont(family="Inter", size=12, weight="normal")
        self.inter_bold_10_font = ctk.CTkFont(family="Inter", size=10, weight="bold")
        self.inter_regular_10_font = ctk.CTkFont(family="Inter", size=10, weight="normal")
        self.logo_img = ctk.CTkImage(
            light_image=Image.open(LOCK_LOGO_PATH),
            size=(16, 16)
        )
        
        self.create_header_section()
        self.create_login_section()
        self.create_private_reportings_section()
        
    def create_header_section(self):
        header_section = ctk.CTkFrame(self, height=100, corner_radius=0, fg_color="#0b101a")
        header_section.pack(fill="x", padx=0, pady=0)
        
        safety_label = ctk.CTkLabel(header_section, text="SAFETY AWARENESS", font=("Inter", 8, "bold"), text_color="#81b2fc", pady=0)
        safety_label.pack(side="top", anchor="w", padx=30, pady=(10, 0))
        
        summary_label = ctk.CTkLabel(header_section, text="Access Your Summary", font=("Inter", 20, "bold"), text_color="#f1f5fc", pady=0)
        summary_label.pack(anchor="w", padx=30)
        
        desc_label = ctk.CTkLabel(header_section, text="Sign in to review reports and manage direction records.", font=self.inter_regular_10_font, text_color="#8b949e", pady=0)
        desc_label.pack(side="top", anchor="w", padx=30, pady=(0, 10))
        
    def create_login_section(self):
        main_container = ctk.CTkFrame(self, fg_color="#0b101a")
        main_container.pack(expand=True, fill="both")
        
        login_frame = ctk.CTkFrame(main_container, height=550, width=450, corner_radius=16, fg_color="#111926", border_width=1, border_color="#273448")
        login_frame.pack(pady=30, anchor="center")
        login_frame.pack_propagate(False)
        
        logo_label = ctk.CTkLabel(login_frame, width=48, height=48, image=self.logo_img, text="", corner_radius=8, fg_color="#203759")
        logo_label.pack(padx=30, pady=(30, 0), anchor="w")
        
        sign_in_lbl = ctk.CTkLabel(login_frame, text="Sign in to MotoPro", font=("Inter", 24, "bold"), text_color="white", padx=0, pady=0)
        sign_in_lbl.pack(pady=(15, 0), padx=30, anchor="w")
        desc_lbl = ctk.CTkLabel(login_frame, text="Administrator and Operator access only.", font=self.inter_regular_10_font, text_color="#9baac0", padx=0, pady=0)
        desc_lbl.pack(padx=30, anchor="w")
        
        username_lbl = ctk.CTkLabel(login_frame, text="Username *", text_color="#9baac0", font=self.inter_regular_10_font)
        username_lbl.pack(anchor="w", padx=30, pady=(30, 0))
        username_input = ctk.CTkEntry(login_frame, corner_radius=8, font=self.inter_regular_12_font, text_color="#f1f5fc", fg_color="#0d1522", border_width=1, border_color="#273448", placeholder_text="Enter your username")
        username_input._entry.grid_configure(padx=10, pady=10)
        username_input.pack(fill="x", padx=30, anchor="n")
        
        password_lbl = ctk.CTkLabel(login_frame, text="Password *", text_color="#9baac0", font=self.inter_regular_10_font)
        password_input = ctk.CTkEntry(login_frame, corner_radius=8, font=self.inter_regular_12_font, text_color="#f1f5fc", fg_color="#0d1522", border_width=1, border_color="#273448", placeholder_text="Enter your password", show="*")
        password_input._entry.grid_configure(padx=10, pady=10)
        password_lbl.pack(anchor="w", padx=30, pady=(15, 0))
        password_input.pack(fill="x", padx=30, anchor="n")
        
        required_lbl = ctk.CTkLabel(login_frame, text="Required fields are marked with *.", font=self.inter_regular_10_font, text_color="#9baac0")
        required_lbl.pack(anchor="w", padx=30, pady=15)
        
        login_btn = ctk.CTkButton(login_frame, text="Login", fg_color="#4b8fff", font=self.inter_regular_12_font, text_color="#f1f5fc", border_spacing=10, cursor="hand2")
        login_btn.pack(fill="x", padx=30, pady=20)
        
        cancel_btn = ctk.CTkButton(login_frame, text="Cancel", fg_color="#1b293e", font=self.inter_regular_12_font, text_color="#f1f5fc", border_spacing=10, cursor="hand2")
        cancel_btn.pack(fill="x", padx=30, pady=(0, 15))    
        
    def create_private_reportings_section(self):
        main_container = ctk.CTkFrame(self, fg_color="#0b101a")
        main_container.pack(expand="True", fill="both")
        main_container.pack_propagate(False)
        
        private_report_lbl = ctk.CTkLabel(main_container, text="Login required for Summary", text_color="#9baac0", font=("Inter", 14, "bold"))
        private_report_lbl.pack(pady=10)
        desc_lbl = ctk.CTkLabel(main_container, text="Live camera and Upload remain available without signing in.", font=self.inter_regular_10_font, text_color="#9baac0")
        desc_lbl.pack()