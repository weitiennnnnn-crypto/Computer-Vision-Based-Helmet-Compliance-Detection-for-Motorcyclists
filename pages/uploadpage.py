import customtkinter as ctk

class UploadPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.create_header_section()
        self.create_upload_section()
        
    def create_header_section(self):
        header_section = ctk.CTkFrame(self, height=100, corner_radius=0, fg_color="#0b101a")
        header_section.pack(fill="x", padx=0, pady=0)
        
        safety_label = ctk.CTkLabel(header_section, text="SAFETY AWARENESS", font=("Inter", 8, "bold"), text_color="#81b2fc", pady=0)
        safety_label.pack(side="top", anchor="w", padx=30, pady=(10, 0))
        
        summary_label = ctk.CTkLabel(header_section, text="Upload Image / Video", font=("Inter", 20, "bold"), text_color="#f1f5fc", pady=0)
        summary_label.pack(anchor="w", padx=30)
        
        desc_label = ctk.CTkLabel(header_section, text="Analyze a saved image or video for helmet compliance.", font=("Inter", 10, "normal"), text_color="#8b949e", pady=0)
        desc_label.pack(side="top", anchor="w", padx=30, pady=(0, 10))
        
    def create_upload_section(self):
        main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="#0b101a")
        main_frame.pack(expand=True, fill="both")
        
        select_media_frame = ctk.CTkFrame(main_frame, height=500, width=600, corner_radius=12, fg_color="#121b19")
        select_media_frame.pack(padx=30, pady=10, side="left")
        select_media_frame.pack_propagate(0)
        select_media_lbl = ctk.CTkLabel(select_media_frame, text="SELECT MEDIA", font=("Inter", 10, "bold"), text_color="#81b2fc", fg_color="transparent")
        select_media_lbl.pack(anchor="w")
        ins_lbl = ctk.CTkLabel(select_media_frame, text="Start with an image or video", font=("Inter", 20, "bold"), text_color="#f1f5fc", fg_color="transparent")
        ins_lbl.pack(anchor="w")
        ins_lbl_2 = ctk.CTkLabel(select_media_frame, text="Choose a clear view of motorcyclists and their helmets.", font=("Inter", 10, "normal"), text_color="#9baac0", fg_color="transparent")
        ins_lbl_2.pack(anchor="w")
        upload_rectangle = ctk.CTkCanvas(select_media_frame, width=400, height=250, bg="#0d1522", highlightthickness=0)
        upload_rectangle.pack(anchor="w")
        upload_rectangle.create_rectangle(
            0, 0, 400, 250,
            outline="#3b567b",
            width=1,
            dash=(12, 4)
        )
        
        
        
        
        
        