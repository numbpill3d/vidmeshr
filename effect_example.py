from moviepy.editor import VideoFileClip
from effect_layer import EffectLayer
import os

def main():
    # Initialize the EffectLayer
    effect_layer = EffectLayer()
    
    print("EffectLayer Demo")
    print("Note: To run with actual files, place a video file and load it with VideoFileClip")
    
    # Example of how to use with an actual clip (uncomment when you have a video file):
    #
    # if os.path.exists("input_video.mp4"):
    #     clip = VideoFileClip("input_video.mp4")
    #     
    #     # Apply random effects to the clip
    #     processed_clip = effect_layer.apply_random_fx(clip)
    #     
    #     # Write the result to a file
    #     if processed_clip:
    #         processed_clip.write_videofile("output_with_effects.mp4")
    #     
    #     # Close the clips to free memory
    #     clip.close()
    #     if processed_clip:
    #         processed_clip.close()
    
    # Demonstrate individual effects conceptually
    print("\nAvailable Effects:")
    print("1. Dithering - Applies Floyd-Steinberg dithering to create a stylized look")
    print("2. Pixel Sort - Sorts rows of pixels by brightness")
    print("3. RGB Split - Creates chromatic aberration by offsetting color channels")
    print("4. VHS Noise - Adds scanlines and static noise for retro effect")
    print("\nThe apply_random_fx method randomly selects 1-2 effects with 50% probability")
    
    # Show how the random effect selection works
    print("\nRandom effect selection demo (10 iterations):")
    for i in range(10):
        # Simulate the random selection process
        import random
        apply_effects = random.random() < 0.5
        if apply_effects:
            num_effects = random.choice([1, 2])
            effect_names = ["Dithering", "Pixel Sort", "RGB Split", "VHS Noise"]
            selected_effects = random.sample(effect_names, num_effects)
            print(f"  Iteration {i+1}: Applying {num_effects} effects - {selected_effects}")
        else:
            print(f"  Iteration {i+1}: No effects applied")

if __name__ == "__main__":
    main()