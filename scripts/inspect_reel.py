"""Create local preview sheets and audio for a human or multimodal reviewer."""
import argparse, json, subprocess, math
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('video',type=Path)
p.add_argument('destination',type=Path)
a=p.parse_args()
src=a.video.resolve(strict=True)
if not src.is_file():
    p.error('Choose a local video file')
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(src)]))
video=next((s for s in meta['streams'] if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic')),None)
if not video:
    p.error('No video track')
duration=float(video.get('duration') or meta['format']['duration'])
if not math.isfinite(duration) or duration<=0:
    p.error('Invalid duration')
out=a.destination.resolve()
out.mkdir(parents=True,exist_ok=False)
def run(*args):
    subprocess.run(['ffmpeg','-nostdin','-n','-v','error','-i',str(src),*args],check=True)
def sheet(label,rate,cols,rows,width,height):
    filters=(f'fps={rate}:round=up:start_time=0,scale={width}:{height}:force_original_aspect_ratio=decrease,'
             f'pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,tile={cols}x{rows}:padding=3')
    run('-map',f"0:{video['index']}",'-an','-vf',filters,'-q:v','2',str(out/(label+'-%03d.jpg')))
run('-map',f"0:{video['index']}",'-an','-vf','trim=end=1.31,scale=540:-2','-fps_mode','passthrough','-q:v','2',str(out/'open-%04d.jpg'))
times=subprocess.check_output(['ffprobe','-v','error','-select_streams',str(video['index']),'-read_intervals','%+2','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',str(src)])
pts=[float(f['best_effort_timestamp_time']) for f in json.loads(times)['frames'] if 'best_effort_timestamp_time' in f]
notes=[f'Duration {duration:.3f}s. Sheets read left to right then down. First tile is ~0s. Advance 0.5s per tile, 10s per sheet. Ignore padding after duration.']
for file,t in zip(sorted(out.glob('open-*.jpg')),pts):
    notes.append(f'{file.name} ~{t-pts[0]:.4f}s')
sheet('timeline',2,5,4,270,480)
run('-map',f"0:{video['index']}",'-an','-vf',f'trim=start={max(0,duration-2)},scale=540:-2,reverse','-frames:v','1',str(out/'last.jpg'))
if any(s['codec_type']=='audio' for s in meta['streams']):
    run('-map','0:a:0','-vn','-ac','1','-ar','24000',str(out/'audio.wav'))
    notes.append('Audio track extracted. Verify alignment with source if streams start at different times.')
else:
    notes.append('No audio track.')
(out/'timing.txt').write_text('\n'.join(notes)+'\n',encoding='utf-8')
print(notes[0],notes[-1])
