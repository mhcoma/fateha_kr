import os

import kr_utils

epk_ext_dirname = "txt for encrypt"

bin_repack_dirname = "repack"

epk_bin_names = [
	"patch00m"
]

picked_epk_filenames = [
]

for epk_bin_name in epk_bin_names:
	print(f"{epk_bin_name} begin.")
	epk_parts = [
		# ("epk", os.path.join(bin_repack_dirname, epk_bin_name, "root", "data", "epk"), os.path.join(epk_ext_dirname, epk_bin_name, "epk")),
		# ("epk en", os.path.join(bin_repack_dirname, epk_bin_name, "root", "data", "locale", "en", "epk"), os.path.join(epk_ext_dirname, epk_bin_name, "epk en")),
		("epk ck", os.path.join(bin_repack_dirname, epk_bin_name, "root", "data", "locale", "ck", "epk"), os.path.join(epk_ext_dirname, epk_bin_name, "epk ck"))
	]

	for epk_part in epk_parts:
		epk_part_name = epk_part[0]
		print(f"{epk_part_name} begin.")
		curr_bin_repack_dirname = epk_part[1]
		if not os.path.isdir(curr_bin_repack_dirname):
			os.makedirs(curr_bin_repack_dirname)
		epk_dirname = epk_part[2]
		
		epk_files = os.listdir(epk_dirname)
		for epk_file in epk_files:
			if picked_epk_filenames:
				if not epk_file in picked_epk_filenames:
					continue
			print(f"{epk_file} encrypt.")
			epk_filename = os.path.join(curr_bin_repack_dirname, f"{epk_file[:-4]}.epk")
			epk_ext_filename = os.path.join(epk_dirname, f"{epk_file[:-4]}.txt")
			kr_utils.epk_encode(epk_file[:-4], epk_ext_filename, epk_filename)
		print(f"{epk_part_name} end.")
	print(f"{epk_bin_name} end.")