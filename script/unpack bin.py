import os

import kr_utils

def unpack_bins(filenames: str, ext_dirname: str, additional_path: str, ext: str):
	for filename in filenames:
		print(f"{filename} begin.")
		current_bin_ext_dirname = os.path.join(ext_dirname, filename)
		kr_utils.mkdir(current_bin_ext_dirname)
		kr_utils.fpd_decode(
			os.path.join(kr_utils.bin_dirname, additional_path, f"{filename}.{ext}"),
			current_bin_ext_dirname
		)
		print(f"{filename} end.")

bin_filenames = [
	# "mge00",
	# "mge01",
	# "pack00d",
	# "pack00m",
	# "pack01d",
	# "pack10d",
	# "pack11d",
	# "pack12d",
	# "pack13d"
	"patch00d"
]

boot_filenames = [
	"smashboot",
	"boot"
]

unpack_bins(bin_filenames, "bin ext", ".", "bin")
# unpack_bins(boot_filenames, "boot ext", "..", "dat")