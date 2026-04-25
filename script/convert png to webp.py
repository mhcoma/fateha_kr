import os

import PIL.Image

import kr_utils

gui_textures_dirname = "gui textures"

gui_textures_subdirnames = os.listdir(gui_textures_dirname)

for gui_textures_subdirname in gui_textures_subdirnames:
	print(f"{gui_textures_subdirname} begin.")
	gui_textures_subdirname_full = os.path.join(gui_textures_dirname, gui_textures_subdirname)
	img_filenames = os.listdir(gui_textures_subdirname_full)
	
	for img_filename in img_filenames:
		if not ".png" in img_filename:
			continue

		img_filename_full = os.path.join(gui_textures_subdirname_full, img_filename)

		img_filename_png_full = img_filename_full.replace(".png", ".webp")

		if not os.path.isfile(img_filename_png_full):
			print(f"\t{img_filename} begin.")
			img = PIL.Image.open(img_filename_full)
			img.save(img_filename_png_full)
			print(f"\t\t{img_filename.replace(".png", ".webp")} saved.")
			print(f"\t{img_filename} end.")

	print(f"{gui_textures_subdirname} end.")