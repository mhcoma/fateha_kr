import os
import io
import shutil

import kr_utils

pack_dirs = [
	"bin ext/pack10d/pack",
	"bin ext/pack11d/pack",
	"bin ext/pack12d/pack",
]

ext_dirname = "dat ext"

for pack_dir in pack_dirs:
	pack_names = [temp_file[:-4] for temp_file in os.listdir(pack_dir) if temp_file.endswith('.dat')]
	
	for pack_name in pack_names:
		print(f"{pack_name} begin.")
		fileinfo_txt_filename_local = f"fileinfo_{pack_name}.txt"
		fileinfo_txt_filename = os.path.join(pack_dir, fileinfo_txt_filename_local)
		dat_filename = os.path.join(pack_dir, f"{pack_name}.dat")

		current_ext_dirname = os.path.join(ext_dirname, pack_name)
		
		kr_utils.mkdir(current_ext_dirname)

		shutil.copy(fileinfo_txt_filename, os.path.join(ext_dirname, fileinfo_txt_filename_local))

		fileinfo_txt_file = open(fileinfo_txt_filename, "r", encoding = "utf-8")
		fileinfo_txt_lines = fileinfo_txt_file.readlines()
		fileinfo_txt_file.close()

		dat_file = open(dat_filename, "rb")
		
		for fileinfo_txt_line in fileinfo_txt_lines:
			fileinfo_txt_file_data = fileinfo_txt_line.split("::")
			curr_filename = f"{fileinfo_txt_file_data[0]}.{fileinfo_txt_file_data[1]}"

			curr_output_filename = os.path.join(current_ext_dirname, curr_filename)
			print(f"\t{curr_filename} begin.")

			curr_output_file = open(curr_output_filename, "w+b")

			curr_output_file_begin = int(fileinfo_txt_file_data[3])
			curr_output_file_length = int(fileinfo_txt_file_data[4])

			dat_file.seek(curr_output_file_begin, io.SEEK_SET)

			curr_output_file_bytes = dat_file.read(curr_output_file_length)
			curr_output_file.write(curr_output_file_bytes)
			curr_output_file.close()

			print(f"\t{curr_filename} end.")

		dat_file.close()

		print(f"{pack_name} end.")