import os
import re

import openpyxl

import kr_utils

script_workbook_dir = "translation sheets"
script_workbook_names = os.listdir(script_workbook_dir)

output_dir = "txt for encrypt/patch00m/epk ck"

epk_ck_ext_dirname = "epk ext/epk ck"

kr_utils.mkdir(output_dir)

ignore_workbook_names = [
	# "00_story.xlsx",
	# "01_other.xlsx",
	# "02_data.xlsx"
]

wrong_epk_names = []

for workbook_index, workbook_name in enumerate(script_workbook_names):
	if workbook_name in ignore_workbook_names:
		continue
	print(f"{workbook_name} file begin.")
	workbook_filename = os.path.join(script_workbook_dir, workbook_name)
	print(f"\t{workbook_name} file open begin.")
	workbook = openpyxl.open(workbook_filename)
	print(f"\t{workbook_name} file open end.")

	if not "data" in workbook_name:
		for sheet_index, sheet in enumerate(workbook.worksheets):
			if sheet_index == 0:
				continue

			kag_name = sheet["b1"].value

			if kag_name == None:
				print(f"\tsheet {sheet_index} wrong pass.")
				continue

			# if kag_name != "真・冒頭-06": continue
			
			epk_name = sheet["c1"].value
			epk_dat_txt = sheet["d1"].value
			epk_format = sheet["e1"].value
			print(f"\tsheet {kag_name} begin.")

			regex = re.compile(r'[^a-zA-Z0-9]')
			epk_name_with_only_alnum = regex.sub('', epk_name)
			if epk_name != epk_name_with_only_alnum:
				wrong_epk_names.append((workbook_name, kag_name, epk_name))
				epk_name = epk_name_with_only_alnum

			output_filename = os.path.join(output_dir, f"{epk_name}.txt")
			epk_lines = [epk_dat_txt + '\n', epk_format + '\n']
			row_index = 5
			
			orig_epk_ck_txt_filename = os.path.join(epk_ck_ext_dirname, f"{epk_name}.txt")
			orig_epk_ck_txt_file = open(orig_epk_ck_txt_filename, "r", encoding = "utf-8")
			orig_epk_ck_data_lines = [orig_epk_ck_data_line.rstrip('\n') for orig_epk_ck_data_line in orig_epk_ck_txt_file.readlines()]
			orig_epk_ck_data_ids = []
			orig_epk_ck_data_labels = []
			orig_epk_ck_data_texts = []
			for orig_epk_ck_data_line in orig_epk_ck_data_lines[2:]:
				orig_epk_ck_data = orig_epk_ck_data_line.split("::")
				orig_epk_ck_data_ids.append(orig_epk_ck_data[0])
				orig_epk_ck_data_labels.append(orig_epk_ck_data[1])
				orig_epk_ck_data_texts.append(orig_epk_ck_data[2])
			orig_epk_ck_txt_file.close()
			orig_epk_ck_data_texts_len = len(orig_epk_ck_data_texts)
			
			while True:
				epk_line_id: str | None = sheet[f"a{row_index}"].value
				if epk_line_id == None: break

				# print(f"{epk_line_id}")

				epk_line_data_label: str | None = sheet[f"b{row_index}"].value
				epk_line_data_text: str | None = sheet[f"c{row_index}"].value
				epk_line_ck_data_text: str | None = sheet[f"d{row_index}"].value

				if epk_line_ck_data_text == None or epk_line_ck_data_text == "":
					orig_epk_ck_data_index = orig_epk_ck_data_ids.index(epk_line_id)
					epk_line_ck_data_text = orig_epk_ck_data_texts[orig_epk_ck_data_index]

				if epk_line_data_text[0] == "　" and epk_line_ck_data_text[0] != "　":
					epk_line_ck_data_text = f"　{epk_line_ck_data_text}"

				dash_character = 'ー'
				epk_line_ck_data_text = epk_line_ck_data_text.translate(
					str.maketrans({
						'﻿': '',
						'—': dash_character,
						'ー': dash_character,
						'–': dash_character,
						'─': dash_character,
						'ㅡ': dash_character
					})
				)
				epk_lines.append(
					f"{epk_line_id}::{epk_line_data_label}::{epk_line_ck_data_text}::\n"
				)
				row_index += 1
			
			output_file = open(output_filename, "w+", encoding = "utf-8", newline = '\n')
			output_file.writelines(epk_lines)
			output_file.close()

			print(f"\tsheet {kag_name} end.")
	else:
		for sheet_index, sheet in enumerate(workbook.worksheets):
			if sheet_index == 0:
				continue
			epk_name = sheet["b1"].value
			epk_dat_txt = sheet["c1"].value
			epk_format = sheet["d1"].value

			is_uistring = epk_name == "uistring"

			print(f"\tSheet {epk_name} begin.")

			output_filename = os.path.join(output_dir, f"{epk_name}.txt")

			epk_tags = epk_format.split("::")[:-1]
			epk_elem_count = len(epk_tags)
			epk_lines = [epk_dat_txt + '\n', epk_format + '\n']

			row_index = 5
			while True:
				epk_line_id: str | None = sheet[f"a{row_index}"].value
				if epk_line_id == None: break

				row_data = []
				for elem_index in range(epk_elem_count):
					elem_value = sheet[f"d{elem_index + row_index}"].value
					if is_uistring:
						for i in range(2 if ((elem_index == 2) and ("omikuji" in row_data[1])) else 1):
							row_data.append("" if elem_value == None else elem_value)
					else:
						row_data.append("" if elem_value == None else elem_value)
				line_text = f"{"::".join(row_data).replace("\n", "\t")}::\n"
				epk_lines.append(line_text)
				row_index += epk_elem_count

			output_file = open(output_filename, "w+", encoding = "utf-8", newline = '\n')
			output_file.writelines(epk_lines)
			output_file.close()

			print(f"\tSheet {epk_name} end.")

	workbook.close()
	print(f"{workbook_name} file end.")

print(wrong_epk_names)