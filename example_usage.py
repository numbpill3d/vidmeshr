import os
from media_loader import MediaLoader

def main():
    # Create a sample directory structure for testing
    sample_dir = "sample_media"
    os.makedirs(sample_dir, exist_ok=True)
    
    # Create subdirectories
    os.makedirs(os.path.join(sample_dir, "videos"), exist_ok=True)
    os.makedirs(os.path.join(sample_dir, "audio"), exist_ok=True)
    os.makedirs(os.path.join(sample_dir, "images"), exist_ok=True)
    
    # Note: In a real scenario, you would place actual media files in these directories
    # For demonstration purposes, we're just showing how the loader works
    
    # Initialize the MediaLoader
    loader = MediaLoader(sample_dir)
    
    # Print summary of loaded media
    media_info = loader.get_all_media_info()
    print("Media Summary:")
    print(f"Videos: {media_info['videos']}")
    print(f"Audios: {media_info['audios']}")
    print(f"Images: {media_info['images']}")
    
    # Print the actual file paths
    print("\nVideo clips found:")
    for video in loader.get_video_clips():
        print(f"  - {video}")
    
    print("\nAudio clips found:")
    for audio in loader.get_audio_clips():
        print(f"  - {audio}")
    
    print("\nStatic images found:")
    for image in loader.get_static_images():
        print(f"  - {image}")
    
    # Convert images to video clips (this creates ImageClip objects)
    print(f"\nConverting {len(loader.get_static_images())} images to video clips...")
    image_video_clips = loader.convert_images_to_video_clips()
    print(f"Created {len(image_video_clips)} image-based video clips with random durations")

if __name__ == "__main__":
    main()