import customtkinter as ctk
from PIL import Image
from config import APP_LOGO_PATH

class TopNavigationBar(ctk.CTkFrame):
    def __init__(self, parent, controller=None):
        super().__init__(parent)
        
        self.controller = controller
        self.tab_buttons = {}
        
        self.inter_medium_18_font = ctk.CTkFont(family="Inter_18pt-Medium", size=18)
        self.inter_regular_12_font = ctk.CTkFont(family="Inter", size=12, weight="normal")
        self.inter_bold_10_font = ctk.CTkFont(family="Inter", size=10, weight="bold")
        self.inter_regular_10_font = ctk.CTkFont(family="Inter", size=10, weight="normal")
        
        self.create_top_navigation(controller)
        
    def create_top_navigation(self, controller):
        
        """Top bar with logo, tabs, and workspace label"""
        top_bar = ctk.CTkFrame(self, height=60, fg_color="#101826", corner_radius=0)
        top_bar.pack(fill="x", padx=0, pady=0, ipady=5)
        top_bar.pack_propagate(0)

        # Logo / Brand
        logo_frame = ctk.CTkFrame(top_bar, fg_color="transparent", corner_radius=8)
        logo_frame.pack(side="left", anchor="w", padx=(30, 0))
        
        logo_image = ctk.CTkImage(
            light_image=Image.open(APP_LOGO_PATH),
            size=(16, 16)
        )
        
        logo_icon = ctk.CTkLabel(logo_frame, height=32, width=32, image=logo_image, text="", fg_color="#1c3a66", corner_radius=6)
        logo_icon.pack(pady=5, padx=(0, 10), side="left")
        
        title_label = ctk.CTkLabel(logo_frame, text="MotoPro", font=("Inter", 18, "bold"), fg_color="transparent")
        title_label.pack(pady=5, side="left")

        # Center Navigation Tabs
        nav_frame = ctk.CTkFrame(top_bar, fg_color="#0b111d", corner_radius=12)
        nav_frame.pack(side="right", expand=False, padx=30, pady=0)
        
        tabs = [
            ("livecam", "Live Camera", 130),
            ("upload", "Upload Image/Video", 150),
            ("login", "Summary", 110)
        ]
        
        for page_key, label_text, btn_width in tabs:
            btn = ctk.CTkButton(
                nav_frame, 
                text=label_text,
                fg_color="#0b111d",
                hover_color="#1d2d50",
                text_color="#8b949e",
                font=self.inter_regular_12_font,
                width=btn_width,
                height=36,
                corner_radius=8,
                cursor="hand2",
                command=lambda key=page_key: self.on_tab_click(key)
            )
            btn.pack(side="left", padx=4, pady=4)
            self.tab_buttons[page_key] = btn
            
        
    def on_tab_click(self, page_key: str):
        for key, btn in self.tab_buttons.items():
            if key == page_key:
                btn.configure(fg_color="#223c61", text_color="#ffffff")
            else:
                btn.configure(fg_color="#0b111d", text_color="#8b949e")
            
        if self.controller is not None:
            self.controller._show_page(page_key)