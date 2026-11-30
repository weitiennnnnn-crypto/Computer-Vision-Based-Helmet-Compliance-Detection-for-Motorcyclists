import cv2
import customtkinter as ctk
from PIL import Image
from config import ALERT_TRI_PATH

class LiveCamPage(ctk.CTkScrollableFrame):
    def __init__(self, parent, controller=None):
        super().__init__(parent, fg_color="#07131d", scrollbar_button_color="#07131d", scrollbar_button_hover_color="#ffffff", scrollbar_fg_color="#07131d", border_width=0)
        self.controller = controller
        
        # --- Camera States Attributes --- 
        self.cap = None
        self.is_running = False
        
        # --- Fonts --- 
        self.inter_medium_18_font = ctk.CTkFont(family="Inter_18pt-Medium", size=18)
        self.inter_regular_12_font = ctk.CTkFont(family="Inter", size=12, weight="normal")
        self.inter_bold_10_font = ctk.CTkFont(family="Inter", size=10, weight="bold")
        self.inter_regular_10_font = ctk.CTkFont(family="Inter", size=10, weight="normal")

        self.create_header_section()
        self.create_main_section()
                
        
    def create_header_section(self):
        header_section = ctk.CTkFrame(self, height=100, corner_radius=0, fg_color="#0b101a")
        header_section.pack(fill="x", padx=0, pady=0)
        
        safety_label = ctk.CTkLabel(header_section, text="SAFETY AWARENESS", font=("Inter", 8, "bold"), text_color="#81b2fc")
        safety_label.pack(side="top", anchor="w", padx=30)
        
        live_cam_label = ctk.CTkLabel(header_section, text="Live Camera", font=("Inter", 20, "bold"), text_color="#f1f5fc")
        live_cam_label.pack(anchor="w", padx=30)
        
        desc_label = ctk.CTkLabel(header_section, text="Monitor helmet compliance in real time.", font=self.inter_regular_10_font, text_color="#8b949e")
        desc_label.pack(side="top", anchor="w", padx=30)
                
                
    def create_main_section(self):
        main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="#0b101a")
        main_frame.pack(expand=True, fill="both")
        main_frame.grid_columnconfigure(0, weight=1)
        
        # First row
        # ===========================================================================
        first_row = ctk.CTkFrame(main_frame, corner_radius=0, fg_color="transparent")
        first_row.grid(row=0, column=0, padx=30, pady=10, sticky="ew")
        
        cam_feed_lbl = ctk.CTkLabel(first_row, text="CAMERA FEED", font=("Inter", 10, "bold"), text_color="#9baac0")
        cam_feed_lbl.pack(side="left", pady=10)
        
        webcam_source_lbl = ctk.CTkLabel(first_row, text="Webcam Source", font=self.inter_regular_10_font, text_color="#9baac0")
        webcam_source_lbl.pack(side="top", anchor="center", pady=10)
        
        
        # Second row
        # ===========================================================================
        second_row = ctk.CTkFrame(main_frame, corner_radius=0, fg_color="transparent")
        second_row.grid(row=1, column=0, padx=30, sticky="ew")
        second_row.grid_columnconfigure(1, weight=1)
        
        self.cam_feed = ctk.CTkLabel(second_row, text="Please open a webcam.", font=("Inter", 16, "normal"), height=500, width=900, corner_radius=12, text_color="#9baac0", fg_color="#121b19")
        self.cam_feed.grid(row=0, column=0, padx=(0, 30))
        
        overview_frame = ctk.CTkFrame(second_row, corner_radius=12, fg_color="#121b29", height=500, width=400)
        overview_frame.grid(row=0, column=1, sticky="nsew")
        overview_frame.pack_propagate(0)
        
        # Detection overview in Second Row 
        overview_lbl = ctk.CTkLabel(overview_frame, text="Detection overview", font=("Inter", 16, "normal"), text_color="#ffffff")
        overview_lbl.pack(side="top", anchor="sw", padx=(20, 0), pady=(20, 0))
        
        frame_lbl = ctk.CTkLabel(overview_frame, text="Current frame - Updates in real time", font=("Inter", 10, "normal"), text_color="#9baac0")
        frame_lbl.pack(side="top", anchor="sw", padx=(20, 0))
        
        motorcyclists_frame = ctk.CTkFrame(overview_frame, fg_color="transparent")
        motorcyclists_frame.pack(expand=True, fill="x")
        motor_view_lbl = ctk.CTkLabel(motorcyclists_frame, text="Motorcyclists in view", font=("Inter", 10, "normal"), text_color="#9baac0")
        motor_view_lbl.pack(anchor="w", padx=(20, 0))
        motorcyclist_count_lbl = ctk.CTkLabel(motorcyclists_frame, text="00", font=("Inter", 50, "bold"), text_color="#ffffff")
        motorcyclist_count_lbl.pack(anchor="w", padx=(20, 0))
        
        helmet_main_container = ctk.CTkFrame(overview_frame, fg_color="transparent")
        helmet_main_container.pack(expand=True, fill="both")
        with_helmet_frame = ctk.CTkFrame(helmet_main_container, fg_color="transparent")
        with_helmet_frame.pack(side="left", padx=(20, 0))
        with_helmet_count_lbl = ctk.CTkLabel(with_helmet_frame, text="00", font=("Inter", 30, "bold"), text_color="#4ad5a2")
        with_helmet_count_lbl.pack(side="top", anchor="w")
        with_helmet_lbl = ctk.CTkLabel(with_helmet_frame, text="With helmet", font=("Inter", 10, "normal"), text_color="#9baac0")
        with_helmet_lbl.pack(side="top", anchor="w")
        
        without_helmet_frame = ctk.CTkFrame(helmet_main_container, fg_color="transparent")
        without_helmet_frame.pack(side="left", padx=(140, 0))
        without_helmet_count_lbl = ctk.CTkLabel(without_helmet_frame, text="00", font=("Inter", 30, "bold"), text_color="#ff8f96")
        without_helmet_count_lbl.pack(side="top", anchor="w")
        without_helmet_lbl = ctk.CTkLabel(without_helmet_frame, text="Without helmet", font=("Inter", 10, "normal"), text_color="#9baac0")
        without_helmet_lbl.pack(side="top", anchor="w")
        
        detection_legend_lbl = ctk.CTkLabel(overview_frame, text="DETECTION LEGEND", font=("Inter", 10, "bold"), text_color="#9baac0")
        detection_legend_lbl.pack(anchor="w", padx=20, pady=(20, 0))
        
        detection_legend_frame = ctk.CTkFrame(overview_frame, fg_color="transparent")
        detection_legend_frame.pack(expand=True, fill="x")
        helmet_detected_lbl = ctk.CTkLabel(detection_legend_frame, text="Helmet detected", font=("Inter", 12, "normal"), fg_color="#15352f", text_color="#4ad5a2", corner_radius=8, padx=10, pady=5)
        helmet_detected_lbl.pack(padx=20, anchor="w", side="left")
        no_helmet_detected_lbl = ctk.CTkLabel(detection_legend_frame, text="No Helmet", font=("Inter", 12, "normal"), fg_color="#3a222d", text_color="#ff8f96", corner_radius=8, padx=10, pady=5)
        no_helmet_detected_lbl.pack(anchor="w", side="left")
         
        reminder_lbl = ctk.CTkLabel(overview_frame, text="Keep riders' heads visible and ensure good lighting for clearer detections.", font=("Inter", 10, "normal"), text_color="#9baac0")
        reminder_lbl.pack(anchor="w", padx=20)
        
        self.start_stop_cam_button = ctk.CTkButton(overview_frame, text="Start Camera", font=("Inter", 12, "normal"), text_color="#f1f5fc", fg_color="#4b8fff", border_spacing=10, cursor="hand2", command=self.toggle_camera)
        self.start_stop_cam_button.pack(expand=True, fill="x", pady=(0, 15), padx=20)
        
        # Third Row
        # ====================================================================
        third_row = ctk.CTkFrame(main_frame, fg_color="#34202b", corner_radius=12, height=70)
        third_row.grid(row=2, column=0, padx=30, sticky="ew", pady=(30, 15))
        third_row.pack_propagate(0)
        
        alert_logo_image = ctk.CTkImage(
            light_image = Image.open(ALERT_TRI_PATH),
            size = (24, 24)
        )
        
        alert_logo = ctk.CTkLabel(third_row, image=alert_logo_image, text="", height=24, width=24, fg_color="transparent")
        alert_logo.pack(padx=20, side="left", pady=20)
    
        alert_container = ctk.CTkFrame(third_row, fg_color="transparent")
        alert_container.pack(anchor="w")
        self.alert_lbl = ctk.CTkLabel(alert_container, text="Start the camera to start monitoring helmet compliance.", text_color="#ff8f96", font=("Inter", 14, "bold"))
        self.alert_lbl.pack(pady=20)
        
        # Forth Row
        # =======================================================
        forth_row = ctk.CTkFrame(main_frame, fg_color="transparent")
        forth_row.grid(row=3, column=0, padx=30, sticky="ew", pady=(15, 30))
        
        cam_connection_lbl = ctk.CTkLabel(forth_row, text="Camera is not connected", font=("Inter", 12, "normal"), text_color="#9baac0")
        cam_connection_lbl.pack(side="left")
        import cv2

        desc_lbl = ctk.CTkLabel(forth_row, text="Live monitoring only. Use Upload Image/Video to save an analysis.", font=("Inter", 12, "normal"), text_color="#9baac0")
        desc_lbl.pack()
    
    def toggle_camera(self):
        if not self.is_running:
            self.start_camera()
        else:
            self.stop_camera()
            
    def start_camera(self):
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            self.cam_connection_lbl.configure(text="Failed to connect to camera.")
            self.alert_lbl.configure(
                text="Unable to access webcam. Check device permissions.",
                text_color="#ff8f96"
            )
            return
        else:
            self.is_running = True
            self.start_stop_cam_button.configure(
                text="Stop Camera",
                fg_color="#a83232",
                hover_color="#c43b3b"
            )
            
            self._update_frame()
            
    def _update_frame(self):
        if not self.is_running or self.cap is None:
            return
        else:
            ret, frame = self.cap.read()
            if ret:
                # 1. BGR -> RGB
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # 2. Convert array to PIL Image
                img = Image.fromarray(rgb_frame)
                
                # 3. Create CTKImage matching your display resolution (900x500)
                ctk_img = ctk.CTkImage(
                    light_image=img,
                    size=(900, 500)
                )
                
                # 4. Push image to display label
                self.cam_feed.configure(image=ctk_img, text="")
                self.cam_feed.image = ctk_img
                
                # 5. Update the frame (~60 FPS)
                self.after(63, self._update_frame)
            else:
                self.stop_camera()
                self.cam_connection_lbl.configure(text="Camera feed lost")
                
    def stop_camera(self):
        self.is_running = False
        
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        
        self.cam_feed.configure(
            image="", 
            text="Please open a webcam.",
            fg_color="#4b8fff",
            hover_color="#3670d9"
        )
        
    def destroy(self):
        self.stop_camera()
        super().destroy()
        
                