import os

import kr_utils

bin_ext_dirname = "bin ext"
epk_ext_dirname = "epk ext"

epk_src_dirnames = [
	os.path.join(bin_ext_dirname, "pack00m", "root", "data")
]
epk_src_dirname = "epk merge"

kr_utils.merge_dir(epk_src_dirnames, epk_src_dirname)

epk_parts = [
	("epk", os.path.join(epk_src_dirname, "epk"), os.path.join(epk_ext_dirname, "epk")),
	("epk ck", os.path.join(epk_src_dirname, "locale", "ck", "epk"), os.path.join(epk_ext_dirname, "epk ck")),
	("epk us", os.path.join(epk_src_dirname, "locale", "us", "epk"), os.path.join(epk_ext_dirname, "epk us"))
]

for epk_part in epk_parts:
	epk_part_name = epk_part[0]
	print(f"{epk_part_name} begin.")
	epk_dirname = epk_part[1]
	curr_epk_ext_dirname = epk_part[2]
	kr_utils.mkdir(curr_epk_ext_dirname)
	
	epk_files = os.listdir(epk_dirname)
	for epk_file in epk_files:
		print(f"{epk_file} decrypt.")
		epk_filename = os.path.join(epk_dirname, epk_file)
		epk_ext_filename = os.path.join(curr_epk_ext_dirname, f"{epk_file[:-4]}.txt")
		kr_utils.epk_decode(epk_file[:-4], epk_filename, epk_ext_filename)
	print(f"{epk_part_name} end.")