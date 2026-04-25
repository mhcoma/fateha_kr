import os
import shutil
import glob

import kr_utils

def copy2_with_logging(src: str, dst: str):
	filename = os.path.split(src)[1]

	shutil.copy2(src, dst)
	print(f"\t{filename} copied.")

def copy2_with_logging_and_renaming_kr_to_ck(src: str, dst: str):
	src_filename = os.path.split(src)[1]

	dst_ck = dst.replace("_kr", "_ck")

	dst_filename = os.path.split(dst_ck)[1]

	shutil.copy2(src, dst_ck)
	print(f"\t{src_filename} copied to {dst_filename}.")

def make_filter(lang, ext):
	def filter(dirname, filenames, logging = True):
		if logging: print(f"{dirname} begin.")
		def filter_cond(filename):
			return os.path.isfile(os.path.join(dirname, filename)) and not ((f".{ext}" in filename) and (f"_{lang}" in filename))
		result = [filename for filename in filenames if filter_cond(filename)]
		if logging: print(f"{dirname} end.")
		return result
	return filter

def move_gui_textures():
	gui_textures_working_dirname = "gui textures"
	gui_textures_repack_dirname = "repack/patch00m/root/data/fuzz/release/root/resident/gui/textures"

	shutil.copytree(
		gui_textures_working_dirname,
		gui_textures_repack_dirname,
		dirs_exist_ok = True,
			ignore = make_filter("ck", "webp"),
		copy_function = copy2_with_logging
	)

def move_mge():
	mge_working_dirname = "mge works"
	mge_repack_dirname = "repack"
	mge_dirname_pairs = [
		("iriya", "mge00/image/iriya"),
		("bgimage", "mge01/bgimage"),
		("bgimage-vita", "mge01/bgimage-vita"),
		("image", "mge01/image"),
		("image-vita", "mge01/image-vita"),
	]

	for mge_dirname_pair in mge_dirname_pairs:
		print(f"{mge_dirname_pair[0]} begin.")
		src_dirname = os.path.join(mge_working_dirname, mge_dirname_pair[0])
		dst_dirname = os.path.join(mge_repack_dirname, mge_dirname_pair[1])

		shutil.copytree(
			src_dirname,
			dst_dirname,
			dirs_exist_ok = True,
			ignore = make_filter("kr", "png"),
			copy_function = copy2_with_logging_and_renaming_kr_to_ck
		)
		print(f"{mge_dirname_pair[0]} end.")

def move_dat():
	dat_working_dirname = "dat working"
	dat_repack_dirname = "dat repack"

	dat_working_subdirnames = os.listdir(dat_working_dirname)

	for dat_working_subdirname in dat_working_subdirnames:
		print(f"{dat_working_subdirname} begin.")

		dat_working_subdirname_full = os.path.join(dat_working_dirname, dat_working_subdirname)
		shutil.copytree(
			dat_working_subdirname_full,
			dat_repack_dirname,
			dirs_exist_ok = True,
			ignore = make_filter("kr", "webp"),
			copy_function = copy2_with_logging_and_renaming_kr_to_ck
		)

		print(f"{dat_working_subdirname} end.")

# move_gui_textures()
# move_dat()
move_mge()