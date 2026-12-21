"""Fetch a single public Instagram Reel and prepare it for editorial review."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit


def normalize(raw):
    raw = raw.strip()
    if '://' not in raw:
        raw = 'https://' + raw
    parts = urlsplit(raw)
    if parts.scheme not in ('http', 'https') or parts.netloc.lower() not in (
            'instagram.com', 'www.instagram.com', 'm.instagram.com'):
        raise ValueError('Expected an Instagram URL.')
    match = re.fullmatch(r'/(?:[A-Za-z0-9._]{1,30}/)?reels?/([A-Za-z0-9_-]{1,64})/?', parts.path)
    if not match or parts.path.startswith('/share/') or match[1] in ('audio', 'feed', 'explore'):
        raise ValueError('Use the direct instagram.com/reel/SHORTCODE/ link.')
    return 'https://www.instagram.com/reel/' + match[1] + '/'


def download(url, folder):
    command = [
        'yt-dlp', '--ignore-config', '--no-plugin-dirs', '--no-cache-dir',
        '--no-playlist', '--playlist-items', '1', '--no-progress',
        '--retries', '1', '--extractor-retries', '1', '--fragment-retries', '1',
        '--socket-timeout', '15', '--max-filesize', '500M',
        '-f', 'bv*+ba/b', '--output', 'reel.%(ext)s', '--', url,
    ]
    result = subprocess.run(command, cwd=folder, capture_output=True, text=True,
                            errors='replace', timeout=180)
    files = [p for p in folder.glob('reel.*') if p.is_file() and p.suffix != '.part']
    if result.returncode or len(files) != 1:
        error = result.stderr.lower()
        if '429' in error or 'rate limit' in error:
            reason = 'Instagram limited access.'
        elif 'login' in error or 'private' in error:
            reason = 'The Reel may require sign-in or be private.'
        elif 'unsupported url' in error or 'no such option' in error:
            reason = 'Check the direct link and update yt-dlp.'
        else:
            reason = 'Check network access, availability, the 500 MB size limit and yt-dlp version.'
        raise RuntimeError('No usable download. ' + reason)
    return files[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url')
    parser.add_argument('--work-dir', type=Path, help='Existing private scratch directory')
    args = parser.parse_args()
    try:
        url = normalize(args.url)
    except ValueError as exc:
        parser.error(str(exc))
    missing = [tool for tool in ('yt-dlp', 'ffmpeg', 'ffprobe') if not shutil.which(tool)]
    if missing:
        parser.error('Missing tools: ' + ', '.join(missing))
    folder = Path(tempfile.mkdtemp(prefix='reel-review-', dir=args.work_dir)).resolve()
    try:
        video = download(url, folder)
        output = folder / 'preview'
        subprocess.run([sys.executable, str(Path(__file__).resolve().with_name('inspect_reel.py')),
                        str(video), str(output)], check=True, timeout=240)
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        shutil.rmtree(folder, ignore_errors=True)
        sys.exit(f'Review preparation failed: {exc} Try an uploaded MP4 or MOV.')
    print('Video:', video)
    print('Review materials:', output)
    print('Timing:', output / 'timing.txt')


if __name__ == '__main__':
    main()
