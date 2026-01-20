from flask import Flask, request, jsonify, send_file
import edge_tts
import asyncio
import tempfile
import os

app = Flask(__name__)

async def get_voices_async():
    """Retrieve all available voices asynchronously."""
    voices = await edge_tts.list_voices()
    return voices

async def generate_speech_async(text, voice, output_file):
    """Generate speech asynchronously and save to file."""
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)

@app.route('/voices', methods=['GET'])
def get_voices():
    """Endpoint to list all available voices."""
    try:
        voices = asyncio.run(get_voices_async())
        # Convert internal objects to dicts if necessary, but list_voices returns dict-like objects
        # We'll filter for relevant fields to keep the response clean
        voice_list = []
        for v in voices:
            voice_list.append({
                "Name": v["Name"],
                "ShortName": v["ShortName"],
                "Gender": v["Gender"],
                "Locale": v["Locale"],
                "FriendlyName": v["FriendlyName"]
            })
        return jsonify(voice_list)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/tts', methods=['POST'])
def tts():
    """Endpoint to generate text-to-speech audio."""
    data = request.json
    
    if not data or 'text' not in data:
        return jsonify({"error": "Missing 'text' in request body"}), 400
    
    text = data['text']
    # Default to a common English voice if not provided
    voice = data.get('voice', 'en-US-AriaNeural')
    
    try:
        # Create a temporary file
        # We use delete=False because we need to close it before reading it back in send_file (on Windows) 
        # or sending it. send_file needs a path.
        # We will assume mp3 format which is standard for edge_tts
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:
            temp_path = temp_file.name
        
        asyncio.run(generate_speech_async(text, voice, temp_path))
        
        # Helper to delete file after request is done? 
        # Flask's send_file doesn't automatically delete.
        # We can read bytes and serve, or use a cleanup mechanism.
        # For simplicity in this demo, we'll read into memory and delete file.
        
        with open(temp_path, 'rb') as f:
            audio_data = f.read()
            
        os.remove(temp_path)
        
        from io import BytesIO
        return send_file(
            BytesIO(audio_data),
            mimetype="audio/mpeg",
            as_attachment=True,
            download_name="speech.mp3"
        )

    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
