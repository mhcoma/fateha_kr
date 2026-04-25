import os

import kr_utils

epk_ck_ext_dirname = "epk ext/epk ck"

bin_dirs = [
	"bin ext/pack00m",
	# "bin ext/patch00m"
]
kag_dirs = [
	"root/data/kag",
	"root/data/kag2"
]

kag_names = []

for bin_dir in bin_dirs:
	for kag_dir in kag_dirs:
		current_kag_dir = os.path.join(bin_dir, kag_dir)
		current_filenames = os.listdir(current_kag_dir)

		for current_filename in current_filenames:
			current_basename, current_extension = current_filename.split('.')
			if current_extension != "ks":
				continue
			if not current_basename in kag_names:
				kag_names.append(current_basename)

kag_names.sort()

txt_filenames = os.listdir(epk_ck_ext_dirname)

pairs = dict()

for kag_name in kag_names:
	print(f"{kag_name} begin.")
	kag_filename = None

	for bin_dir in bin_dirs:
		for kag_dir in kag_dirs:
			current_kag_dir = os.path.join(bin_dir, kag_dir)
			temp_kag_filename = os.path.join(current_kag_dir, f"{kag_name}.ks")
			if os.path.isfile(temp_kag_filename):
				kag_filename = temp_kag_filename
				break
		if kag_filename != None:
			break
		
	if kag_filename == None:
		print(f"\t{kag_name} missing.\n{kag_name} end.")
		continue

	kag_file = open(kag_filename, "r", encoding = "utf-8")
	kag_script = kag_file.read()
	kag_file.close()

	message_index = kag_script.find("$$$message_")

	if message_index == -1:
		print(f"\t{kag_name} has no message.\n{kag_name} end.")
		continue

	key = kag_script[message_index:message_index + 28]

	for txt_filename in txt_filenames:
		epk_name, epk_extension = txt_filename.split('.')
		if kr_utils.is_data_epk_filename(txt_filename):
			continue
		if epk_name in pairs:
			continue
		txt_filename_full = os.path.join(epk_ck_ext_dirname, txt_filename)
		txt_file = open(txt_filename_full, "r", encoding = "utf-8")
		txt_data = txt_file.read()
		txt_file.close()
		if txt_data.find(key) != -1:
			pairs[epk_name] = kag_name
			print(f"\t{kag_name} is {epk_name}.")
			break
	print(f"{kag_name} end.")

for txt_filename in txt_filenames:
	if kr_utils.is_data_epk_filename(txt_filename):
		continue
	epk_name, epk_extension = txt_filename.split('.')
	if not epk_name in pairs:
		print(f"{epk_name} not in pairs.")

kr_utils.save_json(pairs, kr_utils.pairs_filename)