import customtkinter as ctk
from config import BLUE_TEXT, SMALL_FONT, WHITE_TEXT, DARK_BLUE_BG, GREY_TEXT, BTN_DARK_BLUE

class HomePage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.create_first_section()
        self.create_second_section()
    
    def create_first_section(self):
        first_section = ctk.CTkFrame(self, fg_color=DARK_BLUE_BG, corner_radius=0)
        first_section.pack(fill="x")
        workspace_lbl = ctk.CTkLabel(first_section, text="HELMET COMPLIANCE WORKSPACE", text_color=BLUE_TEXT, font=SMALL_FONT, fg_color="transparent")
        workspace_lbl.pack(anchor='w', padx=30, pady=10)
        welcome_lbl = ctk.CTkLabel(first_section, text="Welcome to MotoPro", text_color=WHITE_TEXT, font=("Inter", 32, "bold"), fg_color="transparent")
        welcome_lbl.pack(anchor='w', padx=30)
        desc_lbl = ctk.CTkLabel(first_section, text="A clearer view of rider safety. Monitor helmet compliance live, analyze your footage, or review saved results -- all in one place.", font=("Inter", 12, "normal"), text_color=GREY_TEXT)
        desc_lbl.pack(anchor='w', padx=30, pady=(5, 20))
        
    def create_second_section(self):
        second_section = ctk.CTkFrame(self, fg_color=DARK_BLUE_BG, corner_radius=0)
        second_section.pack(fill="both", expand=True)
        desc_lbl = ctk.CTkLabel(second_section, text="Choose how to get started", font=("Inter", 20, "bold"), text_color=WHITE_TEXT)
        desc_lbl.pack(anchor="w", padx=30)
        desc_lbl2 = ctk.CTkLabel(second_section, text="Open a workspace below, or use the tabs above.", font=("Inter", 10, "normal"), text_color=GREY_TEXT)
        desc_lbl2.pack(anchor="w", padx=30)
        
        workspace_container = ctk.CTkFrame(second_section, fg_color="transparent")
        workspace_container.pack(fill="x", pady=50, padx=30)
        workspace_container.grid_columnconfigure((0, 1, 2), weight=1)
    
        card1 = WorkspaceCard(
            workspace_container, 
            badge_text="REAL TIME MONITORING",
            title_text="Live Camera", 
            desc_text="Monitors riders in real time with your connected camera or webcam sources.",
            button_text="Open Live Camera",
            reminder_text="Live sessions are not saved to Summary"
        )
        card1.grid(row=0, column=0, padx=(0, 15), sticky="ew")
        
        card2 = WorkspaceCard(
            workspace_container, 
            badge_text="IMAGE & VIDEO ANALYSIS",
            title_text="Upload Image/Video",
            desc_text="Check helmet compliance in an image or video and save your analysis.",
            button_text="Upload Image/Video", 
            reminder_text="Review detections before saving your results."
        )
        card2.grid(row=0, column=1, padx=(0, 15), sticky="ew")
        
        card3 = WorkspaceCard(
            workspace_container, 
            badge_text="SAVED RESULTS",
            title_text="Summary",
            desc_text="Review saved analyses, explore records, and track helmet compliance.",
            button_text="View Summary",
            reminder_text="Your saved analyses, brought together.")
        card3.grid(row=0, column=2, sticky="ew")

class WorkspaceCard(ctk.CTkFrame):
    def __init__(
        self,
        parent,
        badge_text: str = "",
        title_text: str = "",
        desc_text: str = "",
        button_text: str = "",
        reminder_text: str = "",
        command=None,
        width: int = 400,
        height: int = 230,
        fg_color: str = "#121b29",
        border_color: str = "#273448",
        border_width: int = 1,
        corner_radius: int = 12,
        **kwargs
    ):
        super().__init__(
            parent,
            width=width,
            height=height,
            fg_color=fg_color,
            border_color=border_color,
            border_width=border_width,
            corner_radius=corner_radius,
            **kwargs
        )
        self.pack_propagate(False)

        # Inner padding container for clean layout isolation
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=24, pady=20)

        # 1. Category Badge
        if badge_text:
            self.badge_lbl = ctk.CTkLabel(
                self.container,
                text=badge_text,
                font=("Inter", 10, "normal"),
                text_color=BLUE_TEXT,
            )
            self.badge_lbl.pack(anchor="w")

        # 2. Card Main Title
        if title_text:
            self.title_lbl = ctk.CTkLabel(
                self.container,
                text=title_text,
                font=("Inter", 20, "bold"),
                text_color="#ffffff",
            )
            self.title_lbl.pack(anchor="w", pady=(2, 0))

        # 3. Description (wraplength ensures text breaks cleanly inside card)
        if desc_text:
            self.desc_lbl = ctk.CTkLabel(
                self.container,
                text=desc_text,
                font=("Inter", 12, "normal"),
                text_color="#8b949e",
                justify="left",
                wraplength=width - 50,
            )
            self.desc_lbl.pack(anchor="w", pady=(6, 0))

        # 4. Action Button
        if button_text:
            self.action_btn = ctk.CTkButton(
                self.container,
                text=button_text,
                font=("Inter", 12, "bold"),
                text_color="#ffffff",
                fg_color="#1f3b64",
                height=40,
                corner_radius=8,
                cursor="hand2",
                command=command,
            )
            self.action_btn.pack(anchor="w", fill="x", pady=(16, 0))

        # 5. Footer Reminder / Hint
        if reminder_text:
            self.reminder_lbl = ctk.CTkLabel(
                self.container,
                text=reminder_text,
                font=("Inter", 10, "normal"),
                text_color="#8b949e",
            )
            self.reminder_lbl.pack(anchor="w", pady=(8, 0))