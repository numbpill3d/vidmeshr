from moviepy.editor import VideoFileClip
from effect_layer import EffectLayer
import os

def main():
    # Initialize the EffectLayer
    effect_layer = EffectLayer()
    
    print("Frame Feedback Effect Demo")
    print("Note: To run with actual files, place a video file and load it with VideoFileClip")
    
    # Example of how to use with an actual clip (uncomment when you have a video file):
    #
    # if os.path.exists("input_video.mp4"):
    #     clip = VideoFileClip("input_video.mp4")
    #     
    #     # Apply frame feedback effect with different decay rates
    #     mild_feedback = effect_layer.apply_frame_feedback(clip, decay_rate=0.3)  # Mild trail
    #     strong_feedback = effect_layer.apply_frame_feedback(clip, decay_rate=0.7)  # Strong trail
    #     
    #     # Write the results to files
    #     mild_feedback.write_videofile("mild_feedback_output.mp4")
    #     strong_feedback.write_videofile("strong_feedback_output.mp4")
    #     
    #     # Close the clips to free memory
    #     clip.close()
    #     mild_feedback.close()
    #     strong_feedback.close()
    
    # Explain the effect
    print("\nFrame Feedback Effect:")
    print("- Each frame is blended with the previous frame at reduced opacity")
    print("- Creates a ghosting/trailing effect where moving objects leave a trace")
    print("- Higher decay_rate values create stronger trails")
    print("- Lower decay_rate values create subtler effects")
    
    print("\nDecay Rate Examples:")
    for rate in [0.1, 0.3, 0.5, 0.7, 0.9]:
        print(f"- decay_rate={rate}: {'Very subtle' if rate < 0.3 else 'Moderate' if rate < 0.6 else 'Strong'} trail effect")

if __name__ == "__main__":
    main()