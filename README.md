# 🎙️ Voice Effects - Audio Recorder with Fun Effects!

A beginner-friendly Python project to learn audio processing while having fun with your voice!

## 🎯 What This Project Does

Record your voice and apply cool effects:
- 🔊 **Echo** - Sound like you're in a canyon
- 🐿️ **Pitch Shift** - Chipmunk voice or deep voice
- 🤖 **Robot Voice** - Classic metallic robot sound
- ⚡ **Speed Change** - Fast forward or slow motion

Perfect for learning:
- Python basics (functions, loops, conditionals)
- Working with external libraries
- Audio processing concepts
- File I/O operations

## 🚀 Setup Instructions

### Step 1: Install Python
Make sure you have Python 3.8 or newer installed.

Check your version:
```bash
python --version
```

### Step 2: Install Dependencies

Navigate to the project folder and install the required libraries:

```bash
cd voice_effects_project
pip install -r requirements.txt
```

This installs:
- `sounddevice` - Records and plays audio
- `soundfile` - Saves audio to files
- `numpy` - Math operations on audio data
- `scipy` - Signal processing for effects

### Step 3: Run the Program

```bash
python voice_effects.py
```

## 📖 How to Use

1. **Record Audio** (Option 1)
   - Choose how long to record (1-30 seconds)
   - Speak into your microphone
   - Audio is saved in memory

2. **Apply Effects** (Options 3-6)
   - Echo: Creates repeating sound
   - Pitch Shift: Enter -12 to 12 (negative = deeper, positive = higher)
   - Robot Voice: Instant robot effect!
   - Speed Change: 0.5 = half speed, 2.0 = double speed

3. **Play Back** (Option 2)
   - Listen to your modified audio

4. **Save** (Option 7)
   - Saves as a `.wav` file
   - Auto-generates filename with timestamp if you don't provide one

## 💡 Example Session

```
1. Record audio → Record yourself saying "Hello, World!" for 3 seconds
2. Apply robot voice → Now it sounds robotic!
3. Play recorded audio → Listen to robot you
4. Apply echo → Add echo effect on top
5. Save audio to file → Save as "robot_echo.wav"
```

## 🔧 Understanding the Code

The code is heavily commented for learning! Here's what each function does:

- `record_audio()` - Captures sound from your mic
- `play_audio()` - Plays audio through speakers
- `save_audio()` - Writes audio to a .wav file
- `apply_echo()` - Adds delayed copies of the sound
- `apply_pitch_shift()` - Changes frequency (pitch)
- `apply_robot_voice()` - Ring modulation effect
- `apply_speed_change()` - Resamples audio for speed change

## 🎓 Learning Challenges

Try these to level up your skills:

### Beginner
- [ ] Record yourself and apply each effect
- [ ] Read through the code comments and understand what each line does
- [ ] Try different parameter values (echo delay, pitch semitones, etc.)

### Intermediate
- [ ] Add a new effect (try reverb or distortion)
- [ ] Add a "combine effects" option that applies multiple effects
- [ ] Add error handling for invalid input
- [ ] Create a function to load existing .wav files

### Advanced
- [ ] Add a real-time visualizer showing the audio waveform
- [ ] Implement an "undo" feature to revert effects
- [ ] Add support for stereo audio (2 channels)
- [ ] Create a batch processing mode to apply effects to multiple files

## 🐛 Troubleshooting

**"No module named 'sounddevice'"**
- Run: `pip install -r requirements.txt`

**"Error opening audio device"**
- Make sure your microphone is connected and enabled
- Check system permissions for microphone access

**Recording is too quiet/loud**
- Your mic volume settings affect recording level
- Adjust in your system settings

**"ValueError: invalid literal for int()"**
- Make sure you're entering numbers where requested
- Don't include spaces or letters

## 📚 What You'll Learn

### Python Concepts
- Functions and parameters
- Loops (`while`, `for`)
- Conditionals (`if`, `elif`, `else`)
- Error handling (`try`/`except`)
- Working with external libraries (`import`)
- Variables and data types

### Audio Concepts
- Sample rate (44.1kHz = CD quality)
- Audio as arrays of numbers
- How effects work mathematically
- WAV file format

## 🎉 Next Steps

Once you're comfortable with this project:

1. **Explore the libraries** - Read documentation for numpy, scipy
2. **Add your own effects** - Search for "audio DSP effects"
3. **Build a GUI version** - Use tkinter to add buttons
4. **Learn about frequency domain** - FFT and spectrograms

## 📝 License

Free to use for learning! Modify and experiment as much as you want.

---

**Have fun and happy coding! 🎵**
