from moviepy.editor import VideoFileClip, AudioFileClip
from remix_engine import RemixEngine
import os

def main():
    # Initialize the RemixEngine
    engine = RemixEngine()
    
    print("Audio-Reactive RemixEngine Demo")
    print("Note: To run with actual files, place video and audio files and load them with MoviePy")
    
    # Example of how to use with actual files (uncomment when you have files):
    #
    # if os.path.exists("input_video.mp4") and os.path.exists("input_audio.wav"):
    #     # Load video and audio
    #     video_clip = VideoFileClip("input_video.mp4")
    #     audio_clip = AudioFileClip("input_audio.wav")
    #     
    #     # Analyze the audio for beats
    #     beat_timestamps = engine.analyze_audio_beats("input_audio.wav")
    #     
    #     # Apply audio-reactive chopping
    #     remixed_clip = engine.chop_and_rearrange(
    #         [video_clip], 
    #         beat_timestamps=beat_timestamps, 
    #         beat_divisor=1,  # Cut on every beat
    #         chaos_level=5
    #     )
    #     
    #     # Write the result
    #     if remixed_clip:
    #         remixed_clip.write_videofile("audio_synced_output.mp4")
    #     
    #     # Close clips to free memory
    #     video_clip.close()
    #     audio_clip.close()
    #     if remixed_clip:
    #         remixed_clip.close()
    
    # Demonstrate the beat analysis concept
    print("\nBeat Analysis Demo:")
    print("The analyze_audio_beats function will detect tempo and beat timestamps from audio files")
    print("These timestamps can then be used to synchronize video cuts to the music")
    
    print("\nBeat Divisor Options:")
    print("- beat_divisor=1: Cut on every beat (fast-paced)")
    print("- beat_divisor=2: Cut on every 2nd beat (moderate pace)")
    print("- beat_divisor=4: Cut on every 4th beat (slower pace)")
    
    # Show how beat divisor affects the filtering
    sample_beats = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
    print(f"\nSample beat timestamps: {sample_beats[:5]}... (first 5 shown)")
    
    divisors = [1, 2, 4]
    for divisor in divisors:
        if divisor == 1:
            filtered = sample_beats
        elif divisor == 2:
            filtered = [sample_beats[i] for i in range(0, len(sample_beats), 2)]
        else:  # divisor == 4
            filtered = [sample_beats[i] for i in range(0, len(sample_beats), 4)]
        
        print(f"With beat_divisor={divisor}: {filtered[:3]}... (first 3 shown)")

if __name__ == "__main__":
    main()