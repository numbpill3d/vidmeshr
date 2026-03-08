# ChaosEditor Media Loader, Remix Engine & Effect Layer

A Python module for ingesting, categorizing, remixing, and applying psychedelic effects to batches of media files for the ChaosEditor application.

## Features

- Recursively scans directories for media files
- Categorizes files into videos, audio, and images
- Converts static images to video clips with random durations
- Applies psychedelic visual effects to video clips
- Audio-reactive remixing synchronized to music beats
- Frame feedback effect for trailing visuals
- Simple GUI for easy operation

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Media Loading
```python
from media_loader import MediaLoader

# Initialize the loader with your media directory
loader = MediaLoader('/path/to/your/media/directory')

# Get categorized media
videos = loader.get_video_clips()
audios = loader.get_audio_clips()
images = loader.get_static_images()

# Convert images to video clips with random durations (2-5 seconds)
image_video_clips = loader.convert_images_to_video_clips()

# Get summary information
media_info = loader.get_all_media_info()
print(media_info)  # {'videos': 2, 'audios': 3, 'images': 5}
```

### Remixing
```python
from remix_engine import RemixEngine
from moviepy.editor import VideoFileClip

# Initialize the remix engine
engine = RemixEngine()

# Load your video clips
clips = [VideoFileClip('video1.mp4'), VideoFileClip('video2.mp4')]

# Chop and rearrange with different chaos levels
remixed_clip = engine.chop_and_rearrange(clips, chaos_level=7)  # High chaos
```

### Applying Visual Effects
```python
from effect_layer import EffectLayer
from moviepy.editor import VideoFileClip

# Initialize the effect layer
effects = EffectLayer()

# Load a video clip
clip = VideoFileClip('input.mp4')

# Apply random effects to the clip (50% chance, 1-2 effects)
processed_clip = effects.apply_random_fx(clip)

# Or apply individual effects to frames
frame = clip.get_frame(0)  # Get first frame
dithered_frame = effects.apply_dithering(frame)
pixel_sorted_frame = effects.apply_pixel_sort(frame)
rgb_split_frame = effects.apply_rgb_split(frame)
vhs_noisy_frame = effects.apply_vhs_noise(frame)

# Apply frame feedback effect
feedback_clip = effects.apply_frame_feedback(clip, decay_rate=0.5)
```

### Using the GUI
```bash
python gui_chaos_editor.py
```

The GUI provides a user-friendly interface with tabs for:
- Media loading and inspection
- Remix settings (chaos level, beat synchronization)
- Effects configuration (frame feedback)
- Output settings and processing

## Supported Formats

- **Video**: MP4, MOV
- **Audio**: WAV, MP3
- **Images**: JPG, PNG, GIF

## Classes

### MediaLoader

Main class for loading and categorizing media files.

#### Methods

- `__init__(input_directory)`: Initialize with input directory path
- `get_video_clips()`: Returns list of video file paths
- `get_audio_clips()`: Returns list of audio file paths
- `get_static_images()`: Returns list of image file paths
- `convert_images_to_video_clips()`: Converts images to ImageClip objects with random durations
- `get_all_media_info()`: Returns dictionary with counts of each media type

### RemixEngine

Main class for remixing and rearranging video clips.

#### Methods

- `__init__()`: Initialize the RemixEngine
- `analyze_audio_beats(audio_path)`: Analyze an audio file to detect beats and return their timestamps
- `chop_and_rearrange(clips, beat_timestamps=None, beat_divisor=1, chaos_level=5)`: Chop video clips into segments aligned with audio beats (if provided) or randomly based on chaos level
- `_chop_by_beats(clips, beat_timestamps, beat_divisor, chaos_level)`: Internal method to chop clips according to beat timestamps
- `_chop_randomly(clips, chaos_level)`: Internal method to chop clips randomly (fallback behavior)
- `apply_chaos_effects(clips, chaos_level=5)`: Apply various chaos effects to clips based on the chaos level

### EffectLayer

Main class for applying psychedelic visual effects to video clips.

#### Methods

- `__init__()`: Initialize the EffectLayer
- `apply_dithering(frame)`: Convert frame to grayscale and apply Floyd-Steinberg dithering
- `apply_pixel_sort(frame)`: Sort rows of pixels by brightness
- `apply_rgb_split(frame)`: Offset RGB channels for chromatic aberration effect
- `apply_vhs_noise(frame)`: Add scanlines and static noise
- `apply_frame_feedback(clip, decay_rate=0.5)`: Apply a frame feedback effect that blends each frame with the previous frame at reduced opacity
- `apply_random_fx(clip)`: Randomly apply 1-2 effects to a clip with 50% probability

### GUI

The application includes a graphical user interface accessible via:

```bash
python gui_chaos_editor.py
```