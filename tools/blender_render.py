#!/usr/bin/env python3
"""Resumable full-quality Blender (Cycles) render: one PNG per frame, frames already on disk are skipped.

Long 3D shots can take many hours on CPU (about 30-60 s a 1080p frame). Run this in the background; if the
session or the container stops, run the same command again and it continues from the first missing frame.

Usage:
  python3 tools/blender_render.py scene.blend out_dir/ [--start 1] [--end 240] [--samples 128]
                                  [--res 1920x1080] [--every 1]
Then:  ffmpeg -framerate 30 -i out_dir/%05d.png -c:v libx264 -crf 14 -pix_fmt yuv420p shot.mp4
--every N renders every Nth frame first (a quick preview of the whole move); run again with --every 1 to fill in.
"""
import argparse, os, sys, time
import bpy

ap = argparse.ArgumentParser()
ap.add_argument("blend"); ap.add_argument("out")
ap.add_argument("--start", type=int); ap.add_argument("--end", type=int)
ap.add_argument("--samples", type=int, default=128)
ap.add_argument("--res", default="1920x1080")
ap.add_argument("--every", type=int, default=1)
a = ap.parse_args()

bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a.blend))
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.device = "CPU"
s.cycles.samples = a.samples
s.cycles.use_adaptive_sampling = True
s.cycles.adaptive_threshold = 0.01
s.cycles.use_denoising = True
w, h = (int(v) for v in a.res.lower().split("x"))
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
s.render.image_settings.file_format = "PNG"
s.render.use_motion_blur = True
os.makedirs(a.out, exist_ok=True)

start = a.start if a.start is not None else s.frame_start
end = a.end if a.end is not None else s.frame_end
todo = [f for f in range(start, end + 1, a.every)
        if not os.path.exists(os.path.join(a.out, f"{f:05d}.png"))]
print(f"{len(todo)} frames to render ({start}-{end}, every {a.every}), {w}x{h}, {a.samples} samples", flush=True)
t0 = time.time()
for i, f in enumerate(todo, 1):
    s.frame_set(f)
    final = os.path.join(a.out, f"{f:05d}.png")
    s.render.filepath = final + ".part.png"   # write to a temp name, rename when complete
    bpy.ops.render.render(write_still=True)
    os.replace(s.render.filepath, final)
    el = time.time() - t0
    print(f"frame {f} done ({i}/{len(todo)}), {el/i:.1f} s/frame, ~{el/i*(len(todo)-i)/60:.0f} min left", flush=True)
print("all frames done", flush=True)
