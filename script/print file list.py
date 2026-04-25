import os
import pathlib
import io

import natsort

import kr_utils

def print_or_write(file, msg):
	if file:
		file.write(f"{msg}\n")
	else:
		print(msg)

def print_filenames(root, output_filename: str | None = None):
	output_file = None
	if output_filename:
		output_file = open(output_filename, "w+", encoding = "utf-8")

	for path, dirname, filenames in os.walk(root):
		path = path.replace('\\', '/')
		print_or_write(output_file, path)
		filenames = natsort.os_sorted(filenames)

		filenames_filtered = [
			filename for filename in filenames if (
				(not "_ck" in filename) and
				(not "_us" in filename) and
				os.path.isfile(os.path.join(path, filename))
			)
		]

		for filename in filenames_filtered:
			filename_basename = pathlib.Path(filename).stem
			print_or_write(output_file, filename_basename)
		
		print_or_write(output_file, "")
	
	if output_file:
		output_file.close()

print_filenames("mge works/iriya", "filenames.txt")