import random
import librosa
from moviepy.editor import concatenate_videoclips, CompositeVideoClip
import math

class RemixEngine:
    """
    A class to handle remixing and rearranging video clips based on chaos level and audio.
    """
    
    def __init__(self):
        """
        Initialize the RemixEngine.
        """
        pass
    
    def analyze_audio_beats(self, audio_path):
        """
        Analyze an audio file to detect beats and return their timestamps.
        
        Args:
            audio_path (str): Path to the audio file
        
        Returns:
            list: List of beat timestamps in seconds
        """
        # Load the audio file
        y, sr = librosa.load(audio_path)
        
        # Detect beats
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
        
        # Convert beat frames to time stamps in seconds
        beat_times = librosa.frames_to_time(beats, sr=sr)
        
        return list(beat_times)
    
    def chop_and_rearrange(self, clips, beat_timestamps=None, beat_divisor=1, chaos_level=5):
        """
        Chop video clips into segments aligned with audio beats.
        
        Args:
            clips (list): List of video clips to process
            beat_timestamps (list): List of beat timestamps in seconds. If None, use random chopping.
            beat_divisor (int): 1, 2, or 4 to determine if we cut on every beat, every 2nd beat, or every 4th beat
            chaos_level (int): Level of chaos from 1-10. Determines how aggressively
                              clips are chopped (shorter durations for higher chaos).
        
        Returns:
            A concatenated video clip from the arranged pool of sub-clips
        """
        if beat_timestamps is not None:
            # Audio-reactive mode: use beat timestamps
            return self._chop_by_beats(clips, beat_timestamps, beat_divisor, chaos_level)
        else:
            # Fallback to random chopping if no beat timestamps provided
            return self._chop_randomly(clips, chaos_level)
    
    def _chop_by_beats(self, clips, beat_timestamps, beat_divisor, chaos_level):
        """
        Internal method to chop clips according to beat timestamps.
        
        Args:
            clips (list): List of video clips to process
            beat_timestamps (list): List of beat timestamps in seconds
            beat_divisor (int): 1, 2, or 4 to determine if we cut on every beat, every 2nd beat, or every 4th beat
            chaos_level (int): Level of chaos from 1-10
        
        Returns:
            A concatenated video clip from the arranged pool of sub-clips
        """
        # Filter beat timestamps based on beat_divisor
        if beat_divisor == 1:
            filtered_beats = beat_timestamps
        elif beat_divisor == 2:
            filtered_beats = [beat_timestamps[i] for i in range(0, len(beat_timestamps), 2)]
        elif beat_divisor == 4:
            filtered_beats = [beat_timestamps[i] for i in range(0, len(beat_timestamps), 4)]
        else:
            raise ValueError("beat_divisor must be 1, 2, or 4")
        
        # Create sub-clips based on beat timestamps
        sub_clip_pool = []
        
        # Calculate total duration needed
        total_duration = max(filtered_beats) if filtered_beats else 0
        
        # If we don't have enough clips to cover the duration, repeat them
        all_clips = []
        current_duration = 0
        while current_duration < total_duration:
            for clip in clips:
                all_clips.append(clip)
                current_duration += clip.duration
                if current_duration >= total_duration:
                    break
        
        # Now assign clips to beat intervals
        for i in range(len(filtered_beats) - 1):
            start_time = filtered_beats[i]
            end_time = filtered_beats[i + 1]
            duration = end_time - start_time
            
            # Pick a random clip from our collection
            selected_clip = random.choice(all_clips)
            
            # Extract a segment of the required duration from the selected clip
            clip_start = random.uniform(0, max(0, selected_clip.duration - duration))
            clip_end = min(clip_start + duration, selected_clip.duration)
            
            if clip_end > clip_start:  # Ensure valid segment
                sub_clip = selected_clip.subclip(clip_start, clip_end)
                sub_clip_pool.append(sub_clip)
        
        # Shuffle the pool randomly based on chaos level
        if chaos_level > 3:  # Only shuffle if chaos level is above 3
            random.shuffle(sub_clip_pool)
        
        # Concatenate all sub-clips into a single video
        if sub_clip_pool:
            result_clip = concatenate_videoclips(sub_clip_pool)
            return result_clip
        else:
            return None
    
    def _chop_randomly(self, clips, chaos_level):
        """
        Internal method to chop clips randomly (fallback behavior).
        
        Args:
            clips (list): List of video clips to process
            chaos_level (int): Level of chaos from 1-10
        
        Returns:
            A concatenated video clip from the shuffled pool of sub-clips
        """
        # Validate chaos_level
        if not 1 <= chaos_level <= 10:
            raise ValueError("chaos_level must be between 1 and 10")
        
        # Calculate the chop interval range based on chaos level
        # Higher chaos level means shorter intervals (more chopping)
        min_interval = max(0.1, 3.0 - (chaos_level * 0.25))  # Range: 0.5 (high chaos) to 3.0 (low chaos)
        max_interval = max(0.5, 5.0 - (chaos_level * 0.35))  # Range: 1.5 (high chaos) to 5.0 (low chaos)
        
        sub_clip_pool = []
        
        # Iterate through each clip and chop it
        for clip in clips:
            # Calculate random chop frequency based on chaos level
            chop_frequency = random.uniform(min_interval, max_interval)
            
            # Get the duration of the clip
            clip_duration = clip.duration
            
            # Chop the clip into sub-clips at the calculated intervals
            start_time = 0.0
            while start_time < clip_duration:
                end_time = min(start_time + chop_frequency, clip_duration)
                
                # Extract sub-clip
                sub_clip = clip.subclip(start_time, end_time)
                
                # Add to the pool
                sub_clip_pool.append(sub_clip)
                
                # Move to the next segment
                start_time = end_time
        
        # Shuffle the pool randomly
        random.shuffle(sub_clip_pool)
        
        # Concatenate all sub-clips into a single video
        if sub_clip_pool:
            result_clip = concatenate_videoclips(sub_clip_pool)
            return result_clip
        else:
            return None
    
    def apply_chaos_effects(self, clips, chaos_level=5):
        """
        Apply various chaos effects to clips based on the chaos level.
        
        Args:
            clips (list): List of video clips to process
            chaos_level (int): Level of chaos from 1-10
        
        Returns:
            list: List of processed clips with applied effects
        """
        processed_clips = []
        
        for clip in clips:
            # Randomly decide whether to apply effects based on chaos level
            if random.random() < chaos_level / 10.0:
                # Apply random transformations based on chaos level
                if chaos_level >= 3:
                    # With higher chaos, randomly flip horizontally
                    if random.random() < chaos_level / 20.0:
                        clip = clip.fx(lambda c: c.fx(lambda x: x.hflip()))
                
                if chaos_level >= 5:
                    # With medium-high chaos, randomly adjust speed
                    if random.random() < chaos_level / 15.0:
                        speed_factor = random.uniform(0.5, 2.0)
                        clip = clip.fx(lambda c: c.speedx(speed_factor))
                
                if chaos_level >= 7:
                    # With high chaos, randomly rotate
                    if random.random() < chaos_level / 25.0:
                        rotation_angle = random.uniform(-30, 30)
                        clip = clip.rotate(rotation_angle)
            
            processed_clips.append(clip)
        
        return processed_clips