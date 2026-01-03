"""
Voice Effects - A fun audio recorder with cool effects!
This program lets you record your voice and apply different audio effects.

Perfect for learning:
- How to work with audio in Python
- Using external libraries (sounddevice, numpy, scipy)
- File I/O operations
- Function creation and organization
"""

# Import statements - bring in external libraries we need
import sounddevice as sd  # sd = shorter name, easier to type
import soundfile as sf
import numpy as np  # np = standard short name for numpy
from scipy import signal
import os
from datetime import datetime


# Global variables - these are accessible throughout the entire program
SAMPLE_RATE = 44100  # How many audio samples per second (44.1kHz is CD quality)
# Think of it like FPS in video - higher = better quality but bigger files


def record_audio(duration=5):
	"""
	Records audio from your microphone.

	Parameters:
		duration (int): How many seconds to record (default is 5)

	Returns:
		numpy array: The recorded audio data as numbers

	How it works:
		- sounddevice captures sound from your mic
		- The sound is converted to numbers (samples)
		- Returns an array where each number represents the sound at that moment
	"""
	print(f"\n🎤 Recording for {duration} seconds...")
	print("Speak into your microphone now!")

	# sd.rec() records audio
	# duration * SAMPLE_RATE = total number of samples needed
	# channels=1 means mono (single channel), not stereo
	audio_data = sd.rec(
		int(duration * SAMPLE_RATE),
		samplerate=SAMPLE_RATE,
		channels=1,
		dtype='float32'  # Type of numbers (floating point for audio)
	)

	# sd.wait() pauses the program until recording is complete
	sd.wait()

	print("✅ Recording complete!")
	return audio_data


def play_audio(audio_data):
	"""
	Plays audio through your speakers/headphones.

	Parameters:
		audio_data (numpy array): The audio to play
	"""
	print("\n🔊 Playing audio...")
	# sd.play() sends audio data to your speakers
	sd.play(audio_data, SAMPLE_RATE)
	sd.wait()  # Wait until playback finishes
	print("✅ Playback complete!")


def save_audio(audio_data, filename=None):
	"""
	Saves audio to a WAV file.

	Parameters:
		audio_data (numpy array): The audio to save
		filename (str): Name for the file (optional)

	Returns:
		str: The filename that was used
	"""
	# If no filename provided, create one with timestamp
	if filename is None:
		# datetime.now() gets current date/time
		# strftime formats it as YYYYMMDD_HHMMSS
		timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
		filename = f"recording_{timestamp}.wav"

	# Make sure filename ends with .wav
	if not filename.endswith('.wav'):
		filename += '.wav'

	# sf.write() saves the audio array to a file
	sf.write(filename, audio_data, SAMPLE_RATE)
	print(f"💾 Saved as: {filename}")
	return filename


def apply_echo(audio_data, delay=0.3, decay=0.5):
	"""
	Adds an echo effect to audio.

	Parameters:
		audio_data (numpy array): Original audio
		delay (float): Time between echoes in seconds (default 0.3)
		decay (float): How much quieter each echo is (0-1, default 0.5)

	Returns:
		numpy array: Audio with echo effect

	How it works:
		- Makes a copy of the original audio
		- Adds a delayed, quieter version of itself
		- Like shouting in a canyon!
	"""
	# Calculate how many samples to delay (delay in seconds × samples per second)
	delay_samples = int(delay * SAMPLE_RATE)

	# Create a copy of the audio to modify
	# np.copy() makes sure we don't change the original
	output = np.copy(audio_data)

	# Add the delayed version
	# [delay_samples:] means "from delay_samples to the end"
	# [:len(output)-delay_samples] means "from start up to the point that fits"
	output[delay_samples:] += decay * audio_data[:len(output)-delay_samples]

	return output


def apply_pitch_shift(audio_data, semitones=5):
	"""
	Changes the pitch of audio (makes it higher or lower).

	Parameters:
		audio_data (numpy array): Original audio
		semitones (int): How many semitones to shift (12 = one octave)
						 Positive = higher pitch, Negative = lower pitch

	Returns:
		numpy array: Pitch-shifted audio

	How it works:
		- Resamples the audio at a different rate
		- Like playing a record faster or slower
		- Then stretches it back to original length
	"""
	# Calculate the pitch shift factor
	# 2^(semitones/12) is the math formula for musical pitch
	# Example: semitones=12 → factor=2 (one octave up)
	factor = 2 ** (semitones / 12)

	# Change the length based on pitch factor
	# If factor > 1, we need MORE samples (higher pitch)
	new_length = int(len(audio_data) / factor)

	# Resample: change the number of samples
	# This is like stretching or squeezing the audio
	indices = np.linspace(0, len(audio_data) - 1, new_length)
	# np.interp() smoothly interpolates between samples
	pitch_shifted = np.interp(indices, np.arange(len(audio_data)), audio_data.flatten())

	# Reshape back to column format (needed for sounddevice)
	return pitch_shifted.reshape(-1, 1)


def apply_robot_voice(audio_data):
	"""
	Makes your voice sound like a robot!

	Parameters:
		audio_data (numpy array): Original audio

	Returns:
		numpy array: Robotized audio

	How it works:
		- Uses a ring modulator (multiplies audio by a sine wave)
		- Creates that classic metallic robot sound
	"""
	# Create a sine wave at 30 Hz (30 cycles per second)
	# This will be our "carrier" frequency
	t = np.linspace(0, len(audio_data) / SAMPLE_RATE, len(audio_data))
	# np.sin() creates a smooth wave that oscillates between -1 and +1
	carrier = np.sin(2 * np.pi * 30 * t).reshape(-1, 1)

	# Multiply the audio by the sine wave
	# This creates the robot effect (amplitude modulation)
	robot = audio_data * carrier

	# Normalize: make sure the volume isn't too loud or too quiet
	# np.max(np.abs()) finds the loudest point
	robot = robot / np.max(np.abs(robot))

	return robot


def apply_speed_change(audio_data, speed=1.5):
	"""
	Changes playback speed (like chipmunk or slow-mo).

	Parameters:
		audio_data (numpy array): Original audio
		speed (float): Speed multiplier (1.5 = faster, 0.5 = slower)

	Returns:
		numpy array: Speed-changed audio

	How it works:
		- Resamples to have fewer or more samples
		- Fewer samples = faster playback
		- More samples = slower playback
	"""
	# Calculate new length based on speed
	# speed=2 means half the samples (plays twice as fast)
	new_length = int(len(audio_data) / speed)

	# Resample the audio
	indices = np.linspace(0, len(audio_data) - 1, new_length)
	speed_changed = np.interp(indices, np.arange(len(audio_data)), audio_data.flatten())

	return speed_changed.reshape(-1, 1)


def main():
	"""
	Main function - this is where the program starts!

	Displays a menu and handles user choices.
	"""
	print("=" * 50)
	print("🎙️  VOICE EFFECTS - Audio Recorder & Processor")
	print("=" * 50)

	# This variable will hold our recorded audio
	# None means "no value yet" in Python
	audio = None

	# Infinite loop - keeps running until user chooses to quit
	while True:
		print("\n📋 MENU:")
		print("1. Record audio")
		print("2. Play recorded audio")
		print("3. Apply echo effect")
		print("4. Apply pitch shift (chipmunk voice)")
		print("5. Apply robot voice")
		print("6. Apply speed change")
		print("7. Save audio to file")
		print("8. Quit")

		# input() displays text and waits for user to type something
		# .strip() removes extra spaces at the beginning/end
		choice = input("\nEnter your choice (1-8): ").strip()

		# if/elif/else - check which option the user chose
		if choice == '1':
			# Ask how long to record
			try:
				# int() converts text to a number
				duration = int(input("How many seconds? (1-30): "))
				# Make sure it's between 1 and 30
				if duration < 1 or duration > 30:
					print("⚠️  Please enter a number between 1 and 30")
					continue  # Skip to next loop iteration

				audio = record_audio(duration)
			except ValueError:
				# ValueError happens if user types something that's not a number
				print("⚠️  Please enter a valid number")

		elif choice == '2':
			if audio is None:
				print("⚠️  No audio recorded yet! Choose option 1 first.")
			else:
				play_audio(audio)

		elif choice == '3':
			if audio is None:
				print("⚠️  No audio recorded yet! Choose option 1 first.")
			else:
				audio = apply_echo(audio)
				print("✨ Echo effect applied!")

		elif choice == '4':
			if audio is None:
				print("⚠️  No audio recorded yet! Choose option 1 first.")
			else:
				try:
					semitones = int(input("Semitones to shift (-12 to 12): "))
					audio = apply_pitch_shift(audio, semitones)
					print("✨ Pitch shift applied!")
				except ValueError:
					print("⚠️  Please enter a valid number")

		elif choice == '5':
			if audio is None:
				print("⚠️  No audio recorded yet! Choose option 1 first.")
			else:
				audio = apply_robot_voice(audio)
				print("✨ Robot voice applied! 🤖")

		elif choice == '6':
			if audio is None:
				print("⚠️  No audio recorded yet! Choose option 1 first.")
			else:
				try:
					speed = float(input("Speed multiplier (0.5-3.0): "))
					if speed < 0.1 or speed > 5.0:
						print("⚠️  Please enter a number between 0.5 and 3.0")
						continue

					audio = apply_speed_change(audio, speed)
					print("✨ Speed change applied!")
				except ValueError:
					print("⚠️  Please enter a valid number")

		elif choice == '7':
			if audio is None:
				print("⚠️  No audio recorded yet! Choose option 1 first.")
			else:
				filename = input("Filename (press Enter for auto-generated): ").strip()
				# if filename is empty string, pass None to use auto-generated name
				save_audio(audio, filename if filename else None)

		elif choice == '8':
			print("\n👋 Thanks for using Voice Effects! Goodbye!")
			break  # Exit the while loop

		else:
			print("⚠️  Invalid choice. Please enter a number between 1 and 8.")


# This special if statement checks if this file is being run directly
# (not imported by another file)
if __name__ == "__main__":
	main()
