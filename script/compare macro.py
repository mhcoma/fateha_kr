import json
import os
import re

import kr_utils

kr_epk_dirname = "txt for encrypt/patch00m/epk ck"
jp_epk_dirname = "epk ext/epk"

epk_filenames = os.listdir(kr_epk_dirname)

mismatch_data = []

pairs_filename = "pairs.json"
pairs = kr_utils.load_json(pairs_filename)

for epk_filename in epk_filenames:
	if len(epk_filename) < 30:
		continue
	kr_epk_filename = os.path.join(kr_epk_dirname, epk_filename)
	jp_epk_filename = os.path.join(jp_epk_dirname, epk_filename)

	kr_epk_file = open(kr_epk_filename, "r", encoding = "utf-8")
	kr_epk_data = [txt_line.split("::")[2] for txt_line in kr_epk_file.readlines()[2:]]
	kr_epk_file.seek(0)
	epk_line_indices = [txt_line.split("::")[1] for txt_line in kr_epk_file.readlines()[2:]]
	kr_epk_file.close()

	jp_epk_file = open(jp_epk_filename, "r", encoding = "utf-8")
	jp_epk_data = [txt_line.split("::")[2] for txt_line in jp_epk_file.readlines()[2:]]
	jp_epk_file.close()

	common_len = len(kr_epk_data)

	for line_index in range(common_len):
		kr_epk_line = kr_epk_data[line_index]
		jp_epk_line = jp_epk_data[line_index]
		epk_line_index = epk_line_indices[line_index]
		
		kr_result = re.findall(r"\[[^\]]*\]", kr_epk_line)
		jp_result = re.findall(r"\[[^\]]*\]", jp_epk_line)
		# kr_result = [x for x in kr_result if "ruby" in x]
		# jp_result = [x for x in jp_result if "ruby" in x]
		kr_result = [x for x in kr_result if not "ruby" in x]
		jp_result = [x for x in jp_result if not "ruby" in x]

		try:
			sheet_name = list(pairs.values())[list(pairs.keys()).index(epk_filename[:-4])]
		except:
			print(epk_filename[:-4])
			continue

		if len(kr_result) == 0: continue

		if kr_result != jp_result:
			mismatch_line = {
				'epk name': epk_filename,
				'sheet name': sheet_name,
				'index': epk_line_index,
				'kr result': kr_result,
				'jp result': jp_result,
				'kr line': kr_epk_line,
				'jp line': jp_epk_line
			}
			mismatch_data.append(mismatch_line)

print(f"item count : {len(mismatch_data)}")

mismatch_filename = "macro_mismatch.json"
kr_utils.save_json(mismatch_data, mismatch_filename)