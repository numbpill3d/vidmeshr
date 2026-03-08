import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
from media_loader import MediaLoader
from remix_engine import RemixEngine
from effect_layer import EffectLayer
from moviepy.editor import VideoFileClip

class ChaosEditorGUI:
    """
    A simple GUI for the ChaosEditor application.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("ChaosEditor - Creative Media Remixer")
        self.root.geometry("800x700")
        
        # Initialize engines
        self.media_loader = None
        self.remix_engine = RemixEngine()
        self.effect_layer = EffectLayer()
        
        # Variables to store settings
        self.input_dir = tk.StringVar()
        self.output_path = tk.StringVar(value="output_video.mp4")
        self.chaos_level = tk.IntVar(value=5)
        self.beat_divisor = tk.IntVar(value=1)
        self.decay_rate = tk.DoubleVar(value=0.5)
        self.audio_file = tk.StringVar()
        
        # Create the GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Main notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Media Loading Tab
        self.create_media_tab(notebook)
        
        # Remix Settings Tab
        self.create_remix_tab(notebook)
        
        # Effects Tab
        self.create_effects_tab(notebook)
        
        # Output Tab
        self.create_output_tab(notebook)
        
        # Progress bar
        self.progress = ttk.Progressbar(self.root, mode='indeterminate')
        self.progress.pack(fill=tk.X, padx=10, pady=(0, 10))
        
    def create_media_tab(self, parent):
        media_frame = ttk.Frame(parent)
        parent.add(media_frame, text="Media Loading")
        
        # Input directory selection
        ttk.Label(media_frame, text="Input Directory:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        dir_frame = ttk.Frame(media_frame)
        dir_frame.grid(row=0, column=1, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        ttk.Entry(dir_frame, textvariable=self.input_dir, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(dir_frame, text="Browse", command=self.browse_input_dir).pack(side=tk.RIGHT)
        
        # Load media button
        ttk.Button(media_frame, text="Load Media", command=self.load_media).grid(row=1, column=0, columnspan=3, pady=10)
        
        # Media info display
        self.media_info_text = tk.Text(media_frame, height=10, width=70)
        self.media_info_text.grid(row=2, column=0, columnspan=3, padx=5, pady=5)
        
        # Scrollbar for media info
        scrollbar = ttk.Scrollbar(media_frame, orient=tk.VERTICAL, command=self.media_info_text.yview)
        scrollbar.grid(row=2, column=3, sticky=tk.NS, pady=5)
        self.media_info_text.configure(yscrollcommand=scrollbar.set)
        
    def create_remix_tab(self, parent):
        remix_frame = ttk.Frame(parent)
        parent.add(remix_frame, text="Remix Settings")
        
        # Chaos level
        ttk.Label(remix_frame, text="Chaos Level (1-10):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        ttk.Scale(remix_frame, from_=1, to=10, variable=self.chaos_level, orient=tk.HORIZONTAL).grid(row=0, column=1, sticky=tk.EW, padx=5, pady=5)
        ttk.Label(remix_frame, textvariable=self.chaos_level).grid(row=0, column=2, padx=5, pady=5)
        
        # Audio file selection
        ttk.Label(remix_frame, text="Audio File (for beat sync):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        audio_frame = ttk.Frame(remix_frame)
        audio_frame.grid(row=1, column=1, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        ttk.Entry(audio_frame, textvariable=self.audio_file, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(audio_frame, text="Browse", command=self.browse_audio).pack(side=tk.RIGHT)
        
        # Beat divisor
        ttk.Label(remix_frame, text="Beat Divisor:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        divisor_frame = ttk.Frame(remix_frame)
        divisor_frame.grid(row=2, column=1, sticky=tk.W, padx=5, pady=5)
        ttk.Radiobutton(divisor_frame, text="Every Beat", variable=self.beat_divisor, value=1).pack(side=tk.LEFT)
        ttk.Radiobutton(divisor_frame, text="Every 2nd Beat", variable=self.beat_divisor, value=2).pack(side=tk.LEFT, padx=(10, 0))
        ttk.Radiobutton(divisor_frame, text="Every 4th Beat", variable=self.beat_divisor, value=4).pack(side=tk.LEFT, padx=(10, 0))
        
        # Info text
        info_text = ("Chaos Level: Controls how aggressively clips are chopped (higher = more chopping)\n" +
                    "Beat Divisor: Controls cutting frequency relative to detected beats\n" +
                    "Leave audio file blank to use random chopping instead of beat-synced")
        ttk.Label(remix_frame, text=info_text, wraplength=600, justify=tk.LEFT).grid(row=3, column=0, columnspan=3, padx=5, pady=10)
        
    def create_effects_tab(self, parent):
        effects_frame = ttk.Frame(parent)
        parent.add(effects_frame, text="Effects")
        
        # Frame feedback settings
        ttk.Label(effects_frame, text="Frame Feedback Decay Rate:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        ttk.Scale(effects_frame, from_=0.0, to=1.0, variable=self.decay_rate, orient=tk.HORIZONTAL, length=300).grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        decay_label = ttk.Label(effects_frame, textvariable=self.decay_rate)
        decay_label.grid(row=0, column=2, padx=5, pady=5)
        
        # Effect description
        effect_desc = ("Frame Feedback: Creates a trailing effect where moving objects leave a trace.\n" +
                      "Higher values create stronger trails, lower values create subtler effects.")
        ttk.Label(effects_frame, text=effect_desc, wraplength=600, justify=tk.LEFT).grid(row=1, column=0, columnspan=3, padx=5, pady=10)
        
    def create_output_tab(self, parent):
        output_frame = ttk.Frame(parent)
        parent.add(output_frame, text="Output")
        
        # Output file selection
        ttk.Label(output_frame, text="Output File:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        output_frame_inner = ttk.Frame(output_frame)
        output_frame_inner.grid(row=0, column=1, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        ttk.Entry(output_frame_inner, textvariable=self.output_path, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(output_frame_inner, text="Browse", command=self.browse_output).pack(side=tk.RIGHT)
        
        # Process button
        self.process_btn = ttk.Button(output_frame, text="Process Media", command=self.start_processing)
        self.process_btn.grid(row=1, column=0, columnspan=3, pady=20)
        
        # Status label
        self.status_label = ttk.Label(output_frame, text="Ready to process", foreground="blue")
        self.status_label.grid(row=2, column=0, columnspan=3, pady=5)
        
    def browse_input_dir(self):
        directory = filedialog.askdirectory()
        if directory:
            self.input_dir.set(directory)
    
    def browse_audio(self):
        file_path = filedialog.askopenfilename(
            title="Select Audio File",
            filetypes=[("Audio files", "*.wav *.mp3"), ("All files", "*.*")]
        )
        if file_path:
            self.audio_file.set(file_path)
    
    def browse_output(self):
        file_path = filedialog.asksaveasfilename(
            title="Save Output Video",
            defaultextension=".mp4",
            filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
        )
        if file_path:
            self.output_path.set(file_path)
    
    def load_media(self):
        if not self.input_dir.get():
            messagebox.showerror("Error", "Please select an input directory first")
            return
        
        try:
            self.media_loader = MediaLoader(self.input_dir.get())
            media_info = self.media_loader.get_all_media_info()
            
            # Display media info
            self.media_info_text.delete(1.0, tk.END)
            self.media_info_text.insert(tk.END, f"Loaded Media:\n")
            self.media_info_text.insert(tk.END, f"Videos: {media_info['videos']}\n")
            self.media_info_text.insert(tk.END, f"Audios: {media_info['audios']}\n")
            self.media_info_text.insert(tk.END, f"Images: {media_info['images']}\n\n")
            
            if media_info['videos'] > 0:
                self.media_info_text.insert(tk.END, "Video Files:\n")
                for video in self.media_loader.get_video_clips():
                    self.media_info_text.insert(tk.END, f"  - {os.path.basename(video)}\n")
            
            if media_info['images'] > 0:
                self.media_info_text.insert(tk.END, "\nImage Files:\n")
                for image in self.media_loader.get_static_images():
                    self.media_info_text.insert(tk.END, f"  - {os.path.basename(image)}\n")
                    
            messagebox.showinfo("Success", f"Loaded {sum(media_info.values())} media files")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load media: {str(e)}")
    
    def start_processing(self):
        # Validate inputs
        if not self.media_loader or not self.media_loader.get_video_clips():
            messagebox.showerror("Error", "Please load media files first")
            return
        
        if not self.output_path.get():
            messagebox.showerror("Error", "Please specify an output file")
            return
        
        # Start processing in a separate thread to prevent GUI freezing
        self.process_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Processing...", foreground="orange")
        self.progress.start()
        
        thread = threading.Thread(target=self.process_media)
        thread.daemon = True
        thread.start()
    
    def process_media(self):
        try:
            # Get video clips
            video_paths = self.media_loader.get_video_clips()
            image_video_clips = self.media_loader.convert_images_to_video_clips()
            
            # Combine all clips
            all_clips = []
            for path in video_paths:
                all_clips.append(VideoFileClip(path))
            all_clips.extend(image_video_clips)
            
            # Get beat timestamps if audio file is provided
            beat_timestamps = None
            if self.audio_file.get() and os.path.exists(self.audio_file.get()):
                beat_timestamps = self.remix_engine.analyze_audio_beats(self.audio_file.get())
            
            # Apply remixing
            remixed_clip = self.remix_engine.chop_and_rearrange(
                all_clips,
                beat_timestamps=beat_timestamps,
                beat_divisor=self.beat_divisor.get(),
                chaos_level=self.chaos_level.get()
            )
            
            # Apply frame feedback effect
            if remixed_clip:
                final_clip = self.effect_layer.apply_frame_feedback(remixed_clip, self.decay_rate.get())
                
                # Write the final video
                final_clip.write_videofile(self.output_path.get(), codec='libx264', audio_codec='aac')
                
                # Close clips to free memory
                for clip in all_clips:
                    clip.close()
                remixed_clip.close()
                final_clip.close()
            
            # Update GUI in main thread
            self.root.after(0, self.processing_complete, "Successfully processed and saved video!")
        
        except Exception as e:
            # Handle error in main thread
            self.root.after(0, self.processing_complete, f"Error during processing: {str(e)}")
    
    def processing_complete(self, message):
        self.process_btn.config(state=tk.NORMAL)
        self.progress.stop()
        if "Error" in message:
            self.status_label.config(text=message, foreground="red")
            messagebox.showerror("Error", message)
        else:
            self.status_label.config(text=message, foreground="green")
            messagebox.showinfo("Success", message)


def main():
    root = tk.Tk()
    app = ChaosEditorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()