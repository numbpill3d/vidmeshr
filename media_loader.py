import os
import glob
import random
from moviepy.editor import ImageClip

class MediaLoader:
    """
    A class to load and categorize media files from a directory.
    Supports video, audio, and image formats.
    """
    
    def __init__(self, input_directory):
        """
        Initialize the MediaLoader with an input directory.
        
        Args:
            input_directory (str): Path to the directory containing media files
        """
        self.input_directory = input_directory
        self.video_extensions = ['.mp4', '.mov']
        self.audio_extensions = ['.wav', '.mp3']
        self.image_extensions = ['.jpg', '.png', '.gif']
        
        # Initialize empty lists for different media types
        self.video_clips = []
        self.audio_clips = []
        self.static_images = []
        
        # Load and categorize media files
        self.load_media()
    
    def load_media(self):
        """
        Recursively scan the input directory and categorize media files.
        """
        # Find all files in the directory and subdirectories
        all_files = []
        for root, dirs, files in os.walk(self.input_directory):
            for file in files:
                all_files.append(os.path.join(root, file))
        
        # Categorize files based on extension
        for file_path in all_files:
            _, ext = os.path.splitext(file_path.lower())
            
            if ext in self.video_extensions:
                self.video_clips.append(file_path)
            elif ext in self.audio_extensions:
                self.audio_clips.append(file_path)
            elif ext in self.image_extensions:
                self.static_images.append(file_path)
    
    def get_video_clips(self):
        """
        Get list of video clip file paths.
        
        Returns:
            list: List of video file paths
        """
        return self.video_clips
    
    def get_audio_clips(self):
        """
        Get list of audio clip file paths.
        
        Returns:
            list: List of audio file paths
        """
        return self.audio_clips
    
    def get_static_images(self):
        """
        Get list of static image file paths.
        
        Returns:
            list: List of image file paths
        """
        return self.static_images
    
    def convert_images_to_video_clips(self):
        """
        Convert static images to video clips with random durations.
        
        Returns:
            list: List of ImageClip objects with random durations
        """
        image_clips = []
        
        for image_path in self.static_images:
            # Generate random duration between 2 and 5 seconds
            duration = random.uniform(2, 5)
            
            # Create an ImageClip with the specified duration
            clip = ImageClip(image_path, duration=duration)
            image_clips.append(clip)
        
        return image_clips
    
    def get_all_media_info(self):
        """
        Get summary information about loaded media.
        
        Returns:
            dict: Dictionary with counts of each media type
        """
        return {
            'videos': len(self.video_clips),
            'audios': len(self.audio_clips),
            'images': len(self.static_images)
        }