from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return "Download IT Bot API is running!"

@app.route('/extract', methods=['POST'])
def extract():
    data = request.json
    url = data.get('url')
    if not url:
        return jsonify({'error': 'URL missing'}), 400
    
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'format': 'best'
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            formats = []
            for f in info.get('formats', []):
                if f.get('url') and f.get('acodec') != 'none' and f.get('vcodec') != 'none':
                    formats.append({
                        'quality': f.get('format_note') or f.get('resolution') or 'MP4',
                        'url': f.get('url'),
                        'ext': f.get('ext', 'mp4')
                    })
            return jsonify({
                'title': info.get('title', 'video'),
                'thumbnail': info.get('thumbnail'),
                'direct_url': info.get('url'),
                'formats': formats[-3:]
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
