import os
import shutil

import kr_utils

dat_working_dirname = "dat working"

for subdir, dirs, files in os.walk(dat_working_dirname):
	print(f"{subdir} begin.")

	for filename in files:
		if "_ck" in filename:
			filename_new = filename.replace("_ck", "_kr")
			src_fullpath = os.path.join(subdir, filename)
			dst_fullpath = os.path.join(subdir, filename_new)
			os.rename(src_fullpath, dst_fullpath)
			print(f"\trenamed {filename} to {filename_new}")