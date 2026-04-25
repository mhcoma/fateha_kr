import os
import sys

import kr_utils

kr_utils.activate_venv()

dest_dirname = "dat merge"

pack_filename = "patch00d"
pack_dirname = f"repack/{pack_filename}"
pack_ext_dirname = "pack"
dat_name = "ex_pack2"

src_dirnames = [
	f"dat ext/{dat_name}",
	"dat repack"
]
fi_ext_filename = os.path.join(pack_ext_dirname, f"fileinfo_{dat_name}.txt")
dat_ext_filename = os.path.join(pack_ext_dirname, f"{dat_name}.dat")

print(f"remove begin.")
kr_utils.rmdir(dest_dirname)
print(f"remove end.")

kr_utils.mkdir(dest_dirname)

kr_utils.merge_dir(src_dirnames, dest_dirname)

filenames = [filename for filename in os.listdir(dest_dirname) if os.path.isfile(os.path.join(dest_dirname, filename))]

fi_dicts = kr_utils.load_fi_json()

kr_utils.mkdir(pack_dirname)

dat_ext_buffer = bytearray()
fi_ext_buffer = ""

current_file_begin = 0

length = len(filenames)

print("make dat begin.")
for index, filename in enumerate(filenames):
	filename_full = os.path.join(dest_dirname, filename)
	print(f"\t[{index + 1}/{length}] {filename} begin.")
	current_fi = None
	for dat_name in kr_utils.dat_priority:
		current_fi_dict = fi_dicts[dat_name]
		if filename in current_fi_dict:
			current_fi = current_fi_dict[filename]
			break

	current_file = open(
		filename_full, "rb"
	)
	current_file_data = current_file.read()
	current_file.close()

	current_file_md5 = kr_utils.get_md5_from_data(current_file_data)
	current_file_length = len(current_file_data)
	dat_ext_buffer += current_file_data
	if not current_fi:
		current_fi = dict()
		filename_split = filename.split('.')
		current_fi['filename'] = filename_split[0]
		current_fi['ext'] = filename_split[1]
		current_fi['unknown1'] = "0"
		current_fi['unknown2'] = "1.0"
		current_fi['unknown3'] = "1"
		current_fi['unknown4'] = "0"
	current_fi_line = f"{current_fi['filename']}::{current_fi['ext']}::{dat_name}.dat::{current_file_begin}::{current_file_length}::{current_file_md5}::{current_fi['unknown1']}::{current_fi['unknown2']}::{current_fi['unknown3']}::{current_fi['unknown4']}::\n"
	fi_ext_buffer += current_fi_line
	current_file_begin += current_file_length
	print(f"\t{filename} end.")
print("make dat end.")

print("write dat begin.")
kr_utils.mkdir(os.path.join(pack_dirname, pack_ext_dirname))
dat_ext_file = open(
	os.path.join(pack_dirname, dat_ext_filename), "wb+"
)
dat_ext_file.write(bytes(dat_ext_buffer))
dat_ext_file.close()
print("write dat end.")

print("write fileinfo begin.")
fi_ext_file = open(
	os.path.join(pack_dirname, fi_ext_filename), "w+", encoding = "utf-8"
)
fi_ext_file.write(fi_ext_buffer)
fi_ext_file.close()
print("write fileinfo end.")

kr_utils.merge_pack(
	[f"bin ext/{pack_filename}", pack_dirname], pack_filename
)