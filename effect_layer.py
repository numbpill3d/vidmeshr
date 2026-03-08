import numpy as np
import cv2
import random
from PIL import Image, ImageDraw
from moviepy.editor import VideoClip
import math

class EffectLayer:
    """
    A class to apply psychedelic visual effects to video clips.
    """
    
    def __init__(self):
        """
        Initialize the EffectLayer.
        """
        pass
    
    def apply_dithering(self, frame):
        """
        Convert the frame to grayscale or limited palette and apply Floyd-Steinberg dithering.
        
        Args:
            frame (numpy.ndarray): Input frame as a numpy array (H, W, C)
        
        Returns:
            numpy.ndarray: Frame with dithering applied
        """
        # Convert frame to float for calculations
        img = frame.astype(np.float32)
        
        # Convert to grayscale
        if len(img.shape) == 3:
            gray = 0.299 * img[:, :, 0] + 0.587 * img[:, :, 1] + 0.114 * img[:, :, 2]
        else:
            gray = img.squeeze()
        
        # Normalize to 0-255 range
        gray = np.clip(gray, 0, 255)
        
        # Floyd-Steinberg dithering
        height, width = gray.shape
        quant_error = np.zeros((height, width), dtype=np.float32)
        
        # Threshold for b/w dithering (can be adjusted)
        threshold = 128
        
        for y in range(height):
            for x in range(width):
                old_pixel = gray[y, x] + quant_error[y, x]
                new_pixel = 255 if old_pixel > threshold else 0
                gray[y, x] = new_pixel
                quant_error[y, x] = old_pixel - new_pixel
                
                # Distribute error to neighboring pixels
                if x + 1 < width:
                    quant_error[y, x + 1] += quant_error[y, x] * 7/16
                if y + 1 < height:
                    if x > 0:
                        quant_error[y + 1, x - 1] += quant_error[y, x] * 3/16
                    quant_error[y + 1, x] += quant_error[y, x] * 5/16
                    if x + 1 < width:
                        quant_error[y + 1, x + 1] += quant_error[y, x] * 1/16
        
        # Convert back to RGB if needed
        if len(frame.shape) == 3:
            result = np.stack([gray, gray, gray], axis=-1)
        else:
            result = gray
        
        return result.astype(np.uint8)
    
    def apply_pixel_sort(self, frame):
        """
        A simple pixel sorting algorithm that sorts rows of pixels by brightness.
        
        Args:
            frame (numpy.ndarray): Input frame as a numpy array (H, W, C)
        
        Returns:
            numpy.ndarray: Frame with pixel sorting applied
        """
        # Convert to PIL Image for easier manipulation
        pil_img = Image.fromarray(frame.astype(np.uint8))
        
        # Convert to RGB if needed
        if pil_img.mode != 'RGB':
            pil_img = pil_img.convert('RGB')
        
        # Convert back to numpy array
        img_array = np.array(pil_img)
        
        # Process each row
        for y in range(img_array.shape[0]):
            row = img_array[y]
            
            # Calculate brightness for each pixel in the row
            brightness = 0.299 * row[:, 0] + 0.587 * row[:, 1] + 0.114 * row[:, 2]
            
            # Get indices that would sort the brightness
            sorted_indices = np.argsort(brightness)
            
            # Apply the sorted indices to reorder the pixels in the row
            img_array[y] = row[sorted_indices]
        
        return img_array.astype(np.uint8)
    
    def apply_rgb_split(self, frame):
        """
        Offset the Red, Green, and Blue channels slightly to create a chromatic aberration/3D effect.
        
        Args:
            frame (numpy.ndarray): Input frame as a numpy array (H, W, C)
        
        Returns:
            numpy.ndarray: Frame with RGB channel splitting applied
        """
        # Ensure frame is in RGB format
        if len(frame.shape) != 3 or frame.shape[2] != 3:
            return frame
        
        h, w, c = frame.shape
        
        # Create offset amounts (can be randomized or fixed)
        offset_x = random.randint(-5, 5)
        offset_y = random.randint(-5, 5)
        
        # Split channels
        r_channel = frame[:, :, 0].copy()
        g_channel = frame[:, :, 1].copy()
        b_channel = frame[:, :, 2].copy()
        
        # Apply offsets to R and B channels (keeping G as reference)
        # For red channel
        r_padded = np.pad(r_channel, ((abs(offset_y), abs(offset_y)), (abs(offset_x), abs(offset_x))), mode='edge')
        r_offset = r_padded[offset_y + abs(offset_y):offset_y + abs(offset_y) + h,
                            offset_x + abs(offset_x):offset_x + abs(offset_x) + w]
        
        # For blue channel (opposite offset to create the effect)
        b_padded = np.pad(b_channel, ((abs(offset_y), abs(offset_y)), (abs(offset_x), abs(offset_x))), mode='edge')
        b_offset = b_padded[-offset_y + abs(offset_y):-offset_y + abs(offset_y) + h,
                            -offset_x + abs(offset_x):-offset_x + abs(offset_x) + w]
        
        # Combine channels back together
        result = np.stack([r_offset, g_channel, b_offset], axis=-1)
        
        return result.astype(np.uint8)
    
    def apply_vhs_noise(self, frame):
        """
        Add scanlines and random static noise.
        
        Args:
            frame (numpy.ndarray): Input frame as a numpy array (H, W, C)
        
        Returns:
            numpy.ndarray: Frame with VHS-style noise applied
        """
        # Make a copy to avoid modifying the original
        result = frame.copy().astype(np.float32)
        
        h, w, c = result.shape
        
        # Add scanlines (every other row darker)
        scanline_mask = np.ones((h, w, 1))
        scanline_mask[::2] = 0.7  # Darken every other row
        result *= scanline_mask
        
        # Add random static noise
        noise_intensity = random.uniform(0.02, 0.08)  # Adjust intensity as needed
        noise = np.random.normal(0, noise_intensity * 255, (h, w, c))
        result += noise
        
        # Clip values to valid range
        result = np.clip(result, 0, 255)
        
        return result.astype(np.uint8)
    
    def apply_frame_feedback(self, clip, decay_rate=0.5):
        """
        Apply a frame feedback effect that blends each frame with the previous frame at reduced opacity.
        
        Args:
            clip: A moviepy video clip
            decay_rate (float): How much of the previous frame to retain (0.0 to 1.0)
        
        Returns:
            A new clip with the frame feedback effect applied
        """
        # Store the previous frame
        prev_frame = None
        
        def frame_feedback_filter(get_frame, t):
            nonlocal prev_frame
            current_frame = get_frame(t).copy().astype(np.float32)
            
            if prev_frame is not None:
                # Blend current frame with previous frame using the decay rate
                blended_frame = current_frame * (1 - decay_rate) + prev_frame * decay_rate
                result_frame = np.clip(blended_frame, 0, 255).astype(np.uint8)
            else:
                # For the first frame, just return the current frame
                result_frame = current_frame.astype(np.uint8)
            
            # Update the previous frame for the next iteration
            prev_frame = result_frame.astype(np.float32)
            
            return result_frame
        
        # Create a new clip with the frame feedback effect applied
        new_clip = clip.fl(frame_feedback_filter)
        
        return new_clip
    
    def apply_random_fx(self, clip):
        """
        Wrapper method that randomly picks 1 or 2 effects to apply to a clip with 50% probability.
        
        Args:
            clip: A moviepy video clip
        
        Returns:
            A new clip with random effects applied
        """
        # Define the possible effects
        effects = [
            lambda f: self.apply_dithering(f),
            lambda f: self.apply_pixel_sort(f),
            lambda f: self.apply_rgb_split(f),
            lambda f: self.apply_vhs_noise(f)
        ]
        
        # Randomly decide whether to apply effects (50% chance)
        if random.random() < 0.5:
            return clip  # No effects applied
        
        # Randomly pick 1 or 2 effects
        num_effects = random.choice([1, 2])
        selected_effects = random.sample(effects, num_effects)
        
        # Apply the selected effects in sequence
        def apply_effects(get_frame, t):
            frame = get_frame(t).copy()
            
            for effect in selected_effects:
                frame = effect(frame)
            
            return frame
        
        # Create a new clip with the effects applied
        new_clip = clip.fl(apply_effects)
        
        return new_clip