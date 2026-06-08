# Smart Attendance System

An intelligent face recognition-based attendance tracking system that uses real-time webcam feed to automatically mark attendance for recognized individuals.

## Features

- **Real-time Face Recognition**: Uses DeepFace with VGG-Face model for accurate facial recognition
- **Webcam Integration**: Live video feed from webcam with visual feedback
- **CSV-based Attendance**: Automatic attendance logging with timestamps
- **Per-Hour Tracking**: Prevents duplicate attendance entries within the same hour
- **Visual Feedback**: Green bounding box and confidence score for recognized faces
- **Performance Optimized**: Processes every 3rd frame to optimize CPU usage
- **1-Minute Cooldown**: Prevents spam detection for the same person

## Project Structure

```
smaatt/
├── att.py                    # Main attendance system script
├── Attendance.csv            # Attendance records (Name, Time)
├── ImagesAttendance/         # Training images folder
│   ├── Sahiti.jpg           # Example training image
│   └── Vishnu.jpg           # Example training image
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Installation

### Prerequisites
- Python 3.7+
- Webcam
- Good lighting conditions for accurate face recognition

### Setup

1. **Clone/Download the project**
   ```bash
   cd smaatt
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Step 1: Add Training Images

Place one clear facial photo per person in the `ImagesAttendance/` folder:
- **Filename format**: `firstname.jpg` or `name.jpg`
- **Image requirements**:
  - Clear, front-facing portrait
  - Good lighting (avoid shadows or glare)
  - Recommended size: 200x200 to 640x480 pixels
  - Supported formats: `.jpg`, `.jpeg`, `.png`

### Step 2: Run the Attendance System

```bash
python att.py
```

### Step 3: Interact with the System

1. **Initialization**: The system loads all training images and starts the webcam
2. **Recognition**: Stand in good lighting, face the camera squarely
3. **Visual Feedback**:
   - 🟢 **Green Box**: Face recognized (attendance marked)
   - 🔴 **Red Text**: No match found
4. **Quit**: Press `q` to exit the program

## Attendance Recording

Attendance records are saved in `Attendance.csv` with the following format:

```
Name,Time
Vishnu,2026-01-05 18:04:22
Sahiti,2026-01-05 19:23:05
Vishnu,2026-01-05 19:21:47
```

- **Per-Hour Deduplication**: Same person can only be marked once per hour
- **Timestamps**: Full date and time (YYYY-MM-DD HH:MM:SS format)

## System Configuration

Key parameters in `att.py` (modifiable):

| Parameter | Current Value | Description |
|-----------|---------------|-------------|
| Frame Skip | 3 | Process every Nth frame (higher = faster but less responsive) |
| Distance Threshold | 0.50 | Face similarity threshold (lower = stricter matching) |
| Model | VGG-Face | DeepFace model for recognition |
| Cooldown | 60 seconds | Minimum time between marking same person |
| Webcam Resolution | 640x480 | Capture frame dimensions |
| FPS | 30 | Frames per second |

## Troubleshooting

### No faces detected
- Ensure good lighting (avoid backlight or shadows)
- Face the camera directly and squarely
- Get closer to the camera (within 2-3 meters)
- Check that training images are clear and well-lit

### False positives/negatives
- Verify training images are clear frontal portraits
- Try adjusting the `distance` threshold in `att.py` (line ~88)
- Remove glasses, hats, or face coverings if possible

### Webcam not working
- Verify webcam is connected and not in use by another application
- Check camera permissions in OS settings
- Try a different camera index if multiple cameras available

### Performance issues
- Increase the frame skip value for faster processing
- Lower the webcam resolution in `att.py`
- Close unnecessary background applications

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| opencv-python | 4.8.1.78 | Webcam capture and video processing |
| numpy | 1.24.3 | Numerical computations |
| pandas | 2.0.3 | CSV file handling and data management |
| deepface | 0.0.75 | Face recognition and verification |
| tensorflow | 2.14.0 | Deep learning backend |

## Technical Details

- **Face Detection**: DeepFace (built-in detection)
- **Face Verification**: VGG-Face model with cosine distance metric
- **Matching Algorithm**: Cosine distance < 0.50 threshold
- **Performance**: ~30 FPS on standard hardware with frame skipping

## Future Enhancements

- [ ] Database integration (MySQL/SQLite instead of CSV)
- [ ] Multi-face detection in single frame
- [ ] Time-based scheduling
- [ ] Face enrollment GUI
- [ ] Report generation
- [ ] Mobile app integration
- [ ] Cloud sync for attendance records

## License

This project is provided as-is for educational and organizational purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Verify all training images are in the correct folder
3. Ensure webcam and lighting conditions are optimal
4. Review console output for error messages

---

**Created**: 2026  
**Last Updated**: June 8, 2026
