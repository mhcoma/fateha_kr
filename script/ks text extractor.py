import os

import kr_utils

def is_macro_line(line) -> bool:
	ignore_chars = ['@', '*', ';']
	for ignore_char in ignore_chars:
		if line[0] == ignore_char:
			return True
	return False

def ks_text_extract(ks_filename, txt_filename) -> None:
	result = []

	ks_file = open(ks_filename, 'r', encoding = "utf-16-le")
	ks_data = ks_file.readlines()

	for ks_line_index, ks_line in enumerate(ks_data):
		ks_line_utf8 = ks_line.encode("utf-8").decode("utf-8-sig")
		if is_macro_line(ks_line_utf8): continue
		line = ks_line_utf8
		result.append(line)

	ks_file.close()

	txt_file = open(txt_filename, 'w+', encoding = "utf-8")
	txt_file.writelines(result)
	txt_file.close()


patch_dirnames = [
]

for ks_dirname in patch_dirnames:
	ext_dirname = f"{ks_dirname} txt"
	kr_utils.mkdir(ks_dirname)

	ks_filenames = os.listdir(ks_dirname)
	for ks_filename in ks_filenames:
		ks_filename_without_ext = ks_filename.split('.')[0]
		txt_filename = f"{ks_filename_without_ext}.txt"
		ks_filename_full = os.path.join(ks_dirname, ks_filename)
		txt_filename_full = os.path.join(ext_dirname, txt_filename)
		ks_text_extract(ks_filename_full, txt_filename_full)