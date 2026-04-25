import os
import shutil
import hashlib
import json
import typing

def mkdir(dirname: str) -> None:
	if not os.path.isdir(dirname):
		os.makedirs(dirname)

def rmdir(dirname: str) -> None:
	if os.path.isdir(dirname):
		shutil.rmtree(dirname)

def cpyfile(src_filename: str, dest_filename) -> None:
	if os.path.isfile(src_filename):
		shutil.copyfile(src_filename, dest_filename)

def mvfile(src_filename: str, dest_filename) -> None:
	if os.path.isfile(src_filename):
		shutil.move(src_filename, dest_filename)

def merge_dir(src_dirnames: list[str], dest_dirname: str) -> None:
	print("merge begin.")
	for src_dirname in src_dirnames:
		print(f"\tcopy {src_dirname} to {dest_dirname} begin.")
		shutil.copytree(src_dirname, dest_dirname, dirs_exist_ok = True)
		print(f"\tcopy {src_dirname} to {dest_dirname} end.")
	print("merge end.")

def get_md5_from_filename(filename: str) -> str:
	file = open(filename, 'rb')
	data = file.read()
	return get_md5_from_data(data)

def get_md5_from_data(data: str) -> str:
	return hashlib.md5(data).hexdigest()

def is_data_epk_filename(filename: str) -> bool:
	for data_epk_name in data_epk_names:
		if data_epk_name in filename:
			return True
	return False

def is_story_kagname(kag_name: str) -> bool:
	words = [
		"おみくじ", "絵馬", "花札"
	]
	for word in words:
		if word in kag_name: return False
	return True

fha_dirname = "D:/SteamLibrary/steamapps/common/Lance/"
bin_dirname = "D:/SteamLibrary/steamapps/common/Lance/obb"
xor_key_filename = "agesmktwotools/parameters/fsn/fpd_key.bin"
fpd_tool_filename = "agesmktwotools/fpd_tool.py"
epk_tool_filename = "agesmktwotools/epk_tool.py"
parameters_filename = "agesmktwotools/parameters/fsn/epk_parameters.json"

data_epk_names = [
	"bgm_data",
	"flaglist_data",
	"ir_item",
	"ir_quiz",
	"popup_data",
	"quiz_oni",
	"statictext",
	"uistring"
]

fi_list_filename = "fi.json"
pairs_filename = "pairs.json"

def fpd_command(folder: str, bin: str, action: str) -> None:
	command = f"python {fpd_tool_filename} --xor-key {xor_key_filename} --fpd-file \"{bin}\" --directory \"{folder}\" {action}"
	os.system(command)

def epk_command(epk_name: str, epk: str, txt: str, action: str) -> None:
	command = f"python {epk_tool_filename} --parameters-file {parameters_filename} --blowfish-key \"{epk_name}\" --epk-file \"{epk}\" --plaintext-file \"{txt}\" {action}"
	os.system(command)

def fpd_encode(src_folder: str, dest_bin: str) -> None:
	fpd_command(src_folder, dest_bin, "encode")

def fpd_decode(src_bin: str, dest_folder: str) -> None:
	fpd_command(dest_folder, src_bin, "decode")

def epk_encode(epk_name: str, src_txt: str, dest_epk: str) -> None:
	epk_command(epk_name, dest_epk, src_txt, "encode")

def epk_decode(epk_name: str, src_epk: str, dest_txt: str) -> None:
	epk_command(epk_name, src_epk, dest_txt, "decode")

def load_fi_json() -> dict[str, int|str]:
	fi_file = open(fi_list_filename, "r", encoding = "utf-8")
	fi_dicts: dict[str, int|str] = json.load(fi_file)
	fi_file.close()
	return fi_dicts

dat_priority = [
	"etc", "ex_pack", "ex_pack2"
]

def compare_list(a_list_orig: list, b_list_orig: list, key = None, print_both = True):
	result_both = []
	result_a_only = []
	result_b_only = []
	result_buffer = []

	if not key:
		key = lambda x:x

	a_list = sorted(a_list_orig, key = key)
	b_list = sorted(b_list_orig, key = key)

	a_index = 0
	b_index = 0

	a_count = len(a_list)
	b_count = len(b_list)

	buffer = ""

	while True:
		a = key(a_list[a_index])
		b = key(b_list[b_index])

		if a < b:
			msg = f"{a:45} | {'':45} | only in a"
			result_buffer.append(msg)
			result_a_only.append(a)
			a_index += 1
			a = key(a_list[a_index])
			continue
		if a > b:
			msg = f"{'':45} | {b:45} | only in b"
			result_buffer.append(msg)
			result_b_only.append(b)
			b_index += 1
			b = key(a_list[b_index])
			continue
		
		if print_both:
			msg = f"{a:45} | {b:45} | both"
			result_buffer.append(msg)
		result_both.append(a)

		a_index += 1
		b_index += 1

		a_left = a_count - a_index
		b_left = b_count - b_index
		if a_left == 0:
			while a_left < b_left:
				b = key(b_list[b_index])
				msg = f"{'':45} | {b:45} | only in b"
				result_buffer.append(msg)
				result_b_only.append(b)
				b_index += 1
				b_left = b_count - b_index
				break
		elif b_left == 0:
			while b_left < a_left:
				a = key(a_list[a_index])
				msg = f"{a:45} | {'':45} | only in a"
				result_buffer.append(msg)
				result_a_only.append(a)
				a_index += 1
				a_left = a_count - a_index
				break
		if a_left == 0 and b_left == 0:
			break
	
	return result_buffer, result_a_only, result_b_only, result_both

def replacer(s, newstring, index, nofail = False):
    if not nofail and index not in range(len(s)):
        raise ValueError("index outside given string")
    if index < 0:
        return newstring + s
    if index > len(s):
        return s + newstring
    return s[:index] + newstring + s[index + 1:]

def save_json(src_dict: typing.Any, dest_filename: str) -> None:
	dest_file = open(dest_filename, "w", encoding = "utf-8")
	json.dump(src_dict, dest_file, ensure_ascii = False, indent = '\t')
	dest_file.close()

def load_json(src_filename: str) -> typing.Any:
	src_file = open(src_filename, "r", encoding = "utf-8")
	res = json.load(src_file)
	src_file.close()
	return res

def activate_venv():
	os.system("python --version")

def zip(output_filename: str, src_dirname: str, prints_command: bool = True):
	output_command = f"bz c \"{output_filename}\" \"{src_dirname}\""
	if prints_command:
		print(output_command)
	os.system(output_command)

def merge_pack(repack_dirnames: list[str], merge_filename: str, ext: str = "bin"):
	merge_dirname = "bin merge"
	merge_path = os.path.join(merge_dirname, merge_filename)

	print(f"remove begin.")
	rmdir(merge_path)
	print(f"remove end.")

	mkdir(merge_path)
	print(f"merge begin.")
	for repack_dirname in repack_dirnames:
		print(f"\tcopy {repack_dirname} to {merge_path} begin.")
		shutil.copytree(repack_dirname, merge_path, dirs_exist_ok = True)
		print(f"\tcopy {repack_dirname} to {merge_path} end.")
	print(f"merge end.")

	print(f"pack begin.")
	fpd_encode(merge_path, f"{merge_filename}.{ext}")
	print(f"pack end.")