import os
import itertools
import re

import openpyxl
import clipboard

import kr_utils

def write_data(output_filename: str):
	workbook_dir = "translation sheets"
	workbook_name = "02_data.xlsx"
	workbook_filename = os.path.join(workbook_dir, workbook_name)

	workbook = openpyxl.open(workbook_filename)
	print(f"\t{workbook_name} file open end.")

	data = []

	for sheet_index, sheet in enumerate(workbook.worksheets):
		if sheet_index != 8:
			continue

		epk_name = sheet["b1"].value
		epk_dat_txt = sheet["c1"].value
		epk_format = sheet["d1"].value

		is_uistring = epk_name == "uistring"

		print(f"\tSheet {epk_name} begin.")

		epk_tags = epk_format.split("::")[:-1]
		epk_elem_count = len(epk_tags)
		epk_lines = [epk_dat_txt + '\n', epk_format + '\n']

		row_index = 5

		while True:
			epk_line_id: str | None = sheet[f"a{row_index}"].value

			if epk_line_id == None: break

			row_data = {}
			for elem_index in range(epk_elem_count):
				elem_tag = sheet[f"b{elem_index + row_index}"].value
				elem_value_jp = sheet[f"c{elem_index + row_index}"].value
				elem_value_ko = sheet[f"d{elem_index + row_index}"].value

				row_data[elem_tag] = [elem_value_jp, elem_value_ko]

			data.append(row_data)
			row_index += epk_elem_count

		print(f"\tSheet {epk_name} end.")
	workbook.close()
	print(f"{workbook_name} file end.")

	kr_utils.save_json(data, output_filename)

def process_data(filename: str):
	data = kr_utils.load_json(filename)

	while True:
		search_text = input()
		if search_text == "": break
		# copy_hogu_data_td(data, search_text)
		# copy_hogu_data_te(data, search_text)
		# copy_data(data, search_text)
		copy_hogu_name(data, search_text)

def convert_quoted_text(text: str) -> str:
	text = text.replace('"', '""')
	if '\n' in text:
		text = f"\"{text}\""
	return text

def remove_parentheses(src: str) -> str:
	if '(' in src or '（' in src:
		src = src.replace('）', '')
		src = src.replace(')', '')
		src = src.replace('（', '\n')
		src = src.replace('(', '\n')
		src = '\n'.join(src.splitlines()[::-1])
	return src

def copy_hogu_data_td(data: list[dict], hogu: str):
	output_text = ""

	for row_data in data:
		label = row_data['label'][0]

		if label == None:
			continue

		label_filter = f"_td_t_{hogu}_"

		if label_filter in label:
			print(label)
			jp_text:str = row_data['string'][0]
			ko_text:str = row_data['string'][1]

			jp_lines = jp_text.splitlines()
			ko_lines = ko_text.splitlines()

			for jp_line, ko_line in itertools.zip_longest(jp_lines, ko_lines, fillvalue = ""):
				output_text += f"{jp_line}\t{ko_line}\n"
	
	clipboard.copy(output_text)
	print(output_text)

def copy_hogu_data_te(data: list[dict], hogu: str):
	output_text = ""

	name_text = ""
	desc_text = ""

	for row_data in data:
		label = row_data['label'][0]

		if label == None:
			continue

		label_filters_name = [
			f"tp_{hogu}",
			f"tb_{hogu}",
		]
		label_filter_desc = f"td_{hogu}"

		if name_text == "":
			for label_filter_name in label_filters_name:
				if label_filter_name in label:
					print(label)
					jp_text:str = remove_parentheses(row_data['string'][0])
					ko_text:str = remove_parentheses(row_data['string'][1])

					jp_lines = jp_text.splitlines()
					ko_lines = ko_text.splitlines()

					for jp_line, ko_line in itertools.zip_longest(jp_lines, ko_lines, fillvalue = ""):
						name_text += f"{jp_line}\t{ko_line}\n"
		if label_filter_desc in label:
			print(label)
			jp_text:str = row_data['string'][0]
			ko_text:str = row_data['string'][1]

			jp_lines = jp_text.splitlines()
			ko_lines = ko_text.splitlines()

			for jp_line, ko_line in itertools.zip_longest(jp_lines, ko_lines, fillvalue = ""):
				desc_text += f"{jp_line}\t{ko_line}\n"
	tdm_text = "消費MP：\t소비MP：\n\n"
	output_text = f"{name_text}{tdm_text}{desc_text}"
	
	clipboard.copy(output_text)
	print(output_text)

def copy_data(data: list[dict], search_text: str | re.Pattern):
	output_text = ""

	for row_data in data:
		label = row_data['label'][0]

		if label == None:
			continue

		if search_text in label:
			print(label)
			jp_text:str = row_data['string'][0]
			ko_text:str = row_data['string'][1]

			jp_lines = jp_text.splitlines()
			ko_lines = ko_text.splitlines()

			for jp_line, ko_line in itertools.zip_longest(jp_lines, ko_lines, fillvalue = ""):
				output_text += f"{jp_line}\t{ko_line}\n"
	
	clipboard.copy(output_text)
	print(output_text)

def copy_hogu_name(data: list[dict], hogu: str | re.Pattern):
	output_text = ""

	for row_data in data:
		label = row_data['label'][0]

		if label == None:
			continue

		label_filters_name = [
			f"hf_tm_{hogu}",
			f"he_tm_{hogu}",
			# f"hf_ti_{hogu}",
			# f"he_ti_{hogu}",
			# f"hf_sp_{hogu}",
			# f"he_sp_{hogu}",
		]
		for label_filter_name in label_filters_name:
			if label_filter_name in label:
				print(label)
				jp_text:str = row_data['string'][0]
				ko_text:str = row_data['string'][1]

				jp_lines = jp_text.splitlines()
				ko_lines = ko_text.splitlines()

				for jp_line, ko_line in itertools.zip_longest(jp_lines, ko_lines, fillvalue = ""):
					output_text += f"{jp_line}\t{ko_line}\n"
	
	clipboard.copy(output_text)
	print(output_text)

filename = "uistring.json"

# write_data(filename)
process_data(filename)