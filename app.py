import customtkinter as ctk
import sys
import os
from pages.livecampage import LiveCamPage
from pages.top_navigation import TopNavigationBar
from pages.loginpage import LoginPage
from pages.footer import Footer
from pages.uploadpage import UploadPage
from pages.homepage import HomePage

ctk.set_appearance_mode("dark") 
ctk.set_default_color_theme("blue") 

class MotoProApp(ctk.CTk): 
    # ------------------------------------------------------------
    # GUI                                                        ||
    # ------------------------------------------------------------
    def __init__(self):
        super().__init__()
        self.title("MotoPro")
        self.geometry("1440x900")
        self.resizable(False, False)
        self.configure(fg_color="#0b0f19")
        self.iconbitmap("assets/img/guard.ico")
        
        # ------------------------------------------------------------
        # CLASS VARIABLES                                           ||
        # ------------------------------------------------------------
        self.is_camera_open = False 
        self.cap = None
        self.video_cap = None
        self.is_video_playing = False
        
        self.loadInterFont()
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.top_nav = TopNavigationBar(self, controller=self)
        self.top_nav.grid(row=0, column=0, sticky="ew")
        ''' 
        self.footer = Footer(self, height=30, fg_color="#0b101a")
        self.footer.pack_propagate(False)
        self.footer.grid(row=2, column=0, sticky="nsew", pady=15)
        '''
        self.frames = {}
        
        for Pages, name in ((HomePage, "homepage"), (LiveCamPage, "livecam"), (UploadPage, "upload"), (LoginPage, "login")):
            frame = Pages(parent=self)
            self.frames[name] = frame
            frame.grid(row=1, column=0, sticky="nsew")
        
        self._show_page("homepage")
        
        
        """
        # Initialize the tabs, 1 Tab View contains 3 tabs now
        self.tabs = ctk.CTkTabview(master=self, width=1000, height=1000, command=self.on_tab_change)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=20)
        self.tabCamera = self.tabs.add("Live Camera")
        self.tabUpload = self.tabs.add("Upload Video")
        self.tabSummary = self.tabs.add("Summary")

        # Live Camera Tab
        # ==============================================================
        # This tab has a camera placeholder, a button
        # 1. Camera Placeholder: To show the video feed
        # 2. Button: To open the camera and start feeding the video in the system
        # ==============================================================
        self.cameraPlaceholder = ctk.CTkLabel(master=self.tabCamera, text="Open Camera", width=500, height=500, corner_radius=10, fg_color="black", font=Inter_font_font)
        self.cameraPlaceholder.pack(pady=20)
        
        self.startCameraButton = ctk.CTkButton(master=self.tabCamera, text="Start Camera", command=self.toggle_camera, width=160, height=40)
        self.startCameraButton.pack(pady=(5, 10))
        
        # Upload Video Tab
        # ==============================================================
        # This tab has a label only (for now)
        # ==============================================================
        
        self.videoPlaceholder = ctk.CTkLabel(master=self.tabUpload, text="Upload Video", width=500, height=500, corner_radius=10, fg_color="black")
        self.videoPlaceholder.pack(pady=20)
        
        self.uploadVideoButton = ctk.CTkButton(master=self.tabUpload, text="Upload Video", command=self.upload_video, width=160, height=40)
        self.uploadVideoButton.pack(pady=(5, 10))
        
        # Summary Tab
        # ==============================================================
        # This tab has a label only (for now)
        # ==============================================================
        self.labelSummary = ctk.CTkLabel(master=self.tabSummary, text="Summary Report", font=("", 20)) 
        self.labelSummary.pack(pady=20)
        """

        
        
        
    # ------------------------------------------------------------
    # METHODS                                                   ||
    # ------------------------------------------------------------
    """
    # Function to close the camera when the tab is changed
    def on_tab_change(self):
        if self.is_camera_open: 
            self.is_camera_open = False
            self.cap.release()
            self.startCameraButton.configure(text="Open Camera")
            self.cameraPlaceholder.configure(image="", text="Open Camera")
        
    # Function to update the video frame in the camera placeholder
    # **************************************************************
    def start_camera(self):
        if self.cap and self.is_camera_open:
            ret, frame = self.cap.read()
            
            # The video frame is successfully read, convert to RGB and display it
            if ret: 
                mirrored_frame = cv2.flip(frame, 1)  # Flip the frame horizontally for a mirror effect
                processed_frame = detect_objects(mirrored_frame)  # Call the detect_objects function to process the frame
                final_frame = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(final_frame)
                self.photo = ctk.CTkImage(light_image=img, size=(500, 500))
                self.cameraPlaceholder.configure(image=self.photo)
                self.cameraPlaceholder.configure(text="")
                self.after(10, self.start_camera)  # Schedule the next frame update
            
    def start_video(self):
        if self.video_cap and self.is_video_playing:
            ret, frame = self.video_cap.read()
            
            if ret: 
                processed_frame = detect_objects(frame)
                final_frame = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(final_frame)
                self.video_photo = ctk.CTkImage(light_image=img, size=(500, 500))
                self.videoPlaceholder.configure(image=self.video_photo)
                self.videoPlaceholder.configure(text="")
                self.after(5, self.start_video)  # Schedule the next frame update
                
            else:
                self.videoPlaceholder.configure(image="", text="Upload Video")
                self.stop_video(finished=True)
        
    def stop_video(self, finished=False):
        self.is_video_playing = False
        if self.video_cap:
            self.video_cap.release()
            self.video_cap = None
        self.uploadVideoButton.configure(state="normal")
            
    # Function to open the camera when the button is clicked
    # **************************************************************
    def toggle_camera(self):
        if not self.is_camera_open: # IF the camera is not open, then open it
            self.cap = cv2.VideoCapture(0)
            if self.cap.isOpened(): # Double confirm camera is open 
                self.is_camera_open = True
                self.startCameraButton.configure(text="Close Camera")
                self.start_camera()
            else: 
                self.cameraPlaceholder.configure(text="Failed to open camera.")
        else: 
            self.is_camera_open = False
            self.cap.release()
            self.startCameraButton.configure(text="Open Camera")
            self.cameraPlaceholder.configure(image="", text="Camera Closed")
            
    # Function to upload a video when the button is clicked
    # **************************************************************
    def upload_video(self):
        file_path = filedialog.askopenfilename(
            title="Select a Video",
            filetypes=[("Video files", "*.mp4 *.avi *.mov *.mkv"), ("All files", "*.*")]
        )
        
        if file_path: 
            self.video_cap = cv2.VideoCapture(file_path)
            if self.video_cap.isOpened():
                self.is_video_playing = True
                self.uploadVideoButton.configure(state="disabled") 
                self.start_video()
    """
    def loadInterFont(self):
        base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
        medium_18_font_path = os.path.join(base_path, "assets", "font", "Inter_18pt-Medium.ttf")
        variable_font_path = os.path.join(base_path, "assets", "font", "Inter-VariableFont_opsz,wght.ttf")
        if not (ctk.FontManager.load_font(medium_18_font_path) or ctk.FontManager.load_font(variable_font_path)): 
            print(f"Warning: Failed to load Inter font")
        else:
            print("Inter font loaded.")
    
    def _show_page(self, page_name: str):
        # Raise the pages so that the user can see
        for name, frame in self.frames.items():
            if name == page_name:
                frame.grid(row=1, column=0, sticky="nsew")
            else:
                frame.grid_remove()

app = MotoProApp() 
app.mainloop()