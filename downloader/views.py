import os
import uuid
import yt_dlp
from django.http import JsonResponse, FileResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_POST
import json
import tempfile
import threading
import time

# Set download folder
DOWNLOAD_FOLDER = os.path.join(settings.BASE_DIR, 'downloads')
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def home(request):
    """Render homepage with a form."""
    return render(request, 'downloader/index.html')


@csrf_exempt
@require_POST
def get_video_info(request):
    """Fetch video info and show which formats include audio"""
    import json
    data = json.loads(request.body.decode('utf-8'))
    video_url = data.get('url')

    if not video_url:
        return JsonResponse({'error': 'No URL provided'}, status=400)

    ydl_opts = {
        'quiet': True,
        'skip_download': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)

        # Best thumbnail
        thumbnail = info.get('thumbnail')
        if not thumbnail and 'thumbnails' in info:
            thumbnails = sorted(
                info.get('thumbnails', []),
                key=lambda x: x.get('width', 0) * x.get('height', 0),
                reverse=True
            )
            thumbnail = thumbnails[0].get('url') if thumbnails else ''

        # Prepare format list with audio/video info
        formats = []
        for f in info.get('formats', []):
            if f.get('ext') not in ['mp4', 'webm']:
                continue

            has_audio = bool(f.get('acodec') and f['acodec'] != 'none')
            has_video = bool(f.get('vcodec') and f['vcodec'] != 'none')
            resolution = f"{f.get('height')}p" if f.get('height') else "Audio Only"
            language = f.get('language') or f.get('lang') or '-'
            filesize = f.get('filesize') or f.get('filesize_approx')

            formats.append({
                'format_id': f.get('format_id'),
                'ext': f.get('ext'),
                'resolution': resolution,
                'has_audio': has_audio,
                'has_video': has_video,
                'quality': f"{resolution} - {f['ext']}",
                'language': language,
                'filesize': round(filesize / (1024 * 1024), 2) if filesize else None,
            })

        # Sort by height (descending)
        formats = sorted(formats, key=lambda x: int(x['resolution'][:-1]) if 'p' in x['resolution'] else 0, reverse=True)

        return JsonResponse({
            'title': info.get('title', 'No Title'),
            'thumbnail': thumbnail,
            'formats': formats,
        })

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

# @csrf_exempt
# @require_POST
# def download_video(request):
#     """Download the selected video with audio merged."""
#     try:
#         data = json.loads(request.body.decode('utf-8'))
#         url = data.get('url')
#         format_id = data.get('format_id')

#         if not url or not format_id:
#             return JsonResponse({'error': 'Missing URL or format selection.'}, status=400)

#         # ✅ Generate unique temp file each time
#         tmpdir = tempfile.gettempdir()
#         unique_filename = f"yt_{uuid.uuid4().hex}.mp4"
#         temp_file = os.path.join(tmpdir, unique_filename)

#         ydl_opts = {
#             'format': f"{format_id}+bestaudio/best",
#             'outtmpl': temp_file,
#             'merge_output_format': 'mp4',
#             'quiet': True,
#         }

#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             ydl.download([url])

#         # Create FileResponse
#         response = FileResponse(open(temp_file, 'rb'), as_attachment=True, filename='YouTube_Video.mp4')

#         # ✅ Start a background thread to delete temp file after delay
#         def delete_temp_file(path):
#             time.sleep(10)  # wait 10 seconds to ensure file is served
#             if os.path.exists(path):
#                 try:
#                     os.remove(path)
#                 except Exception:
#                     pass

#         threading.Thread(target=delete_temp_file, args=(temp_file,), daemon=True).start()

#         return response

#     except Exception as e:
#         return JsonResponse({'error': f'Error downloading video: {str(e)}'}, status=500)
    

@csrf_exempt
@require_POST
def download_video(request):
    """Download the selected video with audio merged."""
    try:
        data = json.loads(request.body.decode('utf-8'))
        url = data.get('url')
        format_id = data.get('format_id')

        if not url or not format_id:
            return JsonResponse({'error': 'Missing URL or format selection.'}, status=400)

        # 1. Generate unique temp file in system's temp directory
        tmpdir = tempfile.gettempdir()
        unique_filename = f"yt_{uuid.uuid4().hex}.mp4"
        temp_file_path = os.path.join(tmpdir, unique_filename)

        ydl_opts = {
            # This format string forces a merge, requiring a disk write (which is temp_file_path)
            'format': f"{format_id}+bestaudio/best", 
            'outtmpl': temp_file_path,
            'merge_output_format': 'mp4',
            'quiet': True,
        }

        # 2. Download and merge (writes to temp_file_path)
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # 3. Open the downloaded temporary file
        temp_file = open(temp_file_path, 'rb')
        
        # 4. Create FileResponse to stream the content
        # Note: The filename here is what the user sees, not the temp file name.
        response = FileResponse(temp_file, as_attachment=True, filename='YouTube_Video.mp4')
        
        # 5. Start a background thread to delete the temp file after a delay
        # This is necessary because the FileResponse object is still reading from the file 
        # as it streams the content to the user's browser.
        def delete_temp_file(path):
            # Give the server time to start streaming the file to the client
            time.sleep(10) 
            if os.path.exists(path):
                try:
                    os.remove(path)
                except Exception:
                    # Logging the exception here is recommended in a production environment
                    pass

        threading.Thread(target=delete_temp_file, args=(temp_file_path,), daemon=True).start()

        return response

    except Exception as e:
        # It's helpful to see the error from yt_dlp or the server
        return JsonResponse({'error': f'Error downloading video: {str(e)}'}, status=500)
    
def download_file(request, filename):
    """Serve downloaded file"""
    filepath = os.path.join(DOWNLOAD_FOLDER, filename)
    if os.path.exists(filepath):
        return FileResponse(open(filepath, 'rb'), as_attachment=True)
    return JsonResponse({'error': 'File not found'}, status=404)
