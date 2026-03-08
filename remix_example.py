from moviepy.editor import VideoFileClip
from remix_engine import RemixEngine
import os

def main():
    # Initialize the RemixEngine
    engine = RemixEngine()
    
    # Note: For actual usage, you would load real video clips
    # For demonstration, we'll show how it would work conceptually
    
    print("RemixEngine Demo")
    print("Note: To run with actual files, place video files in a directory and load them with VideoFileClip")
    
    # Example of how to use with actual clips (uncomment when you have video files):
    # 
    # video_files = ["video1.mp4", "video2.mp4", "video3.mp4"]  # Your actual video files
    # clips = []
    # 
    # for file in video_files:
    #     if os.path.exists(file):
    #         clip = VideoFileClip(file)
    #         clips.append(clip)
    # 
    # # Apply the chop and rearrange with different chaos levels
    # low_chaos_result = engine.chop_and_rearrange(clips, chaos_level=2)  # Low chaos
    # high_chaos_result = engine.chop_and_rearrange(clips, chaos_level=8)  # High chaos
    # 
    # # Write the results to files
    # if low_chaos_result:
    #     low_chaos_result.write_videofile("low_chaos_output.mp4")
    # if high_chaos_result:
    #     high_chaos_result.write_videofile("high_chaos_output.mp4")
    
    # Demonstrate the concept with some mock data
    print("\nChaos Level Effects:")
    print("- Level 1-3: Longer segments, less chopping")
    print("- Level 4-6: Moderate chopping")
    print("- Level 7-10: Aggressive chopping, short segments")
    
    # Show how chaos level affects the intervals
    for level in [1, 5, 10]:
        # Calculate intervals based on chaos level (using the same logic as in the class)
        min_interval = max(0.1, 3.0 - (level * 0.25))
        max_interval = max(0.5, 5.0 - (level * 0.35))
        print(f"- Chaos Level {level}: Chop intervals between {min_interval:.2f}s and {max_interval:.2f}s")

if __name__ == "__main__":
    main()