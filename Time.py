import json
import os
import random
import pandas as pd
from pydub import AudioSegment
import glob

def load_json_file(json_path):
    """Load and parse JSON file"""
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def find_valid_segments(normalized_text):
    """Find segments between 5-7 seconds in length"""
    valid_segments = []
    
    # Look at individual segments and combinations of consecutive segments
    for i in range(len(normalized_text)):
        current_duration = 0
        current_text = []
        j = i
        
        while j < len(normalized_text):
            segment = normalized_text[j]
            duration = segment['end'] - segment['start']
            current_duration += duration
            
            # If we exceed 7 seconds, break
            if current_duration > 7:
                break
                
            current_text.append(segment['text'])
            
            # If we're between 5-7 seconds, save this combination
            if 5 <= current_duration <= 7:
                valid_segments.append({
                    'start': normalized_text[i]['start'],
                    'end': segment['end'],
                    'text': ' '.join(current_text),
                    'duration': current_duration
                })
            j += 1
    
    return valid_segments

def process_audio_files(input_dir, output_dir, target_count=1100):
    """Process audio files to generate target number of segments"""
    results = []
    segments_created = 0
    
    # Get all JSON files
    json_files = glob.glob(os.path.join(input_dir, '*.json'))
    
    # Keep processing until we reach target count
    while segments_created < target_count and json_files:
        # Shuffle json_files to randomize selection
        random.shuffle(json_files)
        
        for json_path in json_files:
            if segments_created >= target_count:
                break
                
            # Construct audio path (assuming same name, different extension)
            audio_path = os.path.splitext(json_path)[0] + '.wav'  # Adjust extension if needed
            
            if not os.path.exists(audio_path):
                print(f"Warning: Audio file not found for {json_path}")
                continue
                
            try:
                # Load JSON data
                data = load_json_file(json_path)
                
                # Find valid segments
                valid_segments = find_valid_segments(data['normalized'])
                
                if not valid_segments:
                    print(f"No valid 5-7 second segments found in {json_path}")
                    continue
                
                # Randomly select segments from this file
                # Take up to 3 segments from each file to ensure variety
                segments_to_take = min(3, target_count - segments_created, len(valid_segments))
                selected_segments = random.sample(valid_segments, segments_to_take)
                
                # Load audio file
                audio = AudioSegment.from_wav(audio_path)
                
                for idx, selected_segment in enumerate(selected_segments):
                    # Generate unique output filename
                    base_name = os.path.splitext(os.path.basename(audio_path))[0]
                    output_filename = f"{base_name}seg{segments_created+1:04d}.wav"
                    output_path = os.path.join(output_dir, output_filename)
                    
                    # Trim and export audio
                    start_ms = selected_segment['start'] * 1000
                    end_ms = selected_segment['end'] * 1000
                    trimmed_audio = audio[start_ms:end_ms]
                    trimmed_audio.export(output_path, format='wav')
                    
                    # Save mapping information
                    results.append({
                        'audio_file': output_filename,
                        'transcription': selected_segment['text']
                    })
                    
                    segments_created += 1
                    print(f"Created segment {segments_created}/{target_count}")
                    
                    if segments_created >= target_count:
                        break
                        
            except Exception as e:
                print(f"Error processing {json_path}: {str(e)}")
                continue
    
    return results

def main():
    # Set your input and output directories
    input_dir = "C:/Users/hp/Downloads/v1_Punjabi_train/Punjabi/v1/train"
    output_dir = "C:/Users/hp/Downloads/Ai4bharath_punjabi"  # This will contain both audio files and CSV
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Process files to get 1100 segments
    results = process_audio_files(input_dir, output_dir, target_count=1100)
    
    # Create mapping CSV in the same directory as audio files
    if results:
        df = pd.DataFrame(results)
        csv_path = os.path.join(output_dir, 'mapping.csv')
        df.to_csv(csv_path, index=False)
        print(f"\nCreated mapping file at {csv_path}")
        print(f"Total segments created: {len(results)}")
    else:
        print("No results to save")

if __name__ == "__main__":
    main()