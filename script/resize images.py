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
		if not "_ck" in img_filename:
			continue
		if not "@4x" in img_filename:
			continue
		if not ".webp" in img_filename:
			continue
		img_filename_2x = img_filename.replace("@4x", "@2x")
		img_filename_1x = img_filename.replace("@4x", "")

		img_filename_full = os.path.join(gui_textures_subdirname_full, img_filename)
		img_filename_2x_full = os.path.join(gui_textures_subdirname_full, img_filename_2x)
		img_filename_1x_full = os.path.join(gui_textures_subdirname_full, img_filename_1x)

		exists_2x = os.path.isfile(img_filename_2x_full)
		exists_1x = os.path.isfile(img_filename_1x_full)

		if (exists_2x and exists_1x):
			continue

		print(f"\t{img_filename} begin.")

		img = PIL.Image.open(img_filename_full)

		if (img.size[0] % 6 != 0) or (img.size[1] % 6 != 0):
			print(f"\t{img_filename} end.")
			continue

		if not exists_2x:
			img_2x = img.resize((img.size[0] // 2, img.size[1] // 2), resample = PIL.Image.Resampling.BICUBIC)
			img_2x.save(img_filename_2x_full)
			print(f"\t\t{img_filename_2x} saved.")

		if not exists_1x:
			img_1x = img.resize((img.size[0] // 3, img.size[1] // 3), resample = PIL.Image.Resampling.BICUBIC)
			img_1x.save(img_filename_1x_full)
			print(f"\t\t{img_filename_1x} saved.")

		print(f"\t{img_filename} end.")

	print(f"{gui_textures_subdirname} end.")