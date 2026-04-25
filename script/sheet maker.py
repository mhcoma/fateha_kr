import os

import openpyxl
import openpyxl.worksheet.worksheet
import openpyxl.utils
import openpyxl.styles

import kr_utils

pairs = kr_utils.load_json(kr_utils.pairs_filename)

story_workbook = openpyxl.Workbook()
other_workbook = openpyxl.Workbook()

story_index = 0
other_index = 0

epk_ext_dir = "epk ext/epk"
kor_ks_dir = "old patch/old patch txt/kr ks txt"

column_width = [5, 10, 100, 100, 100, 100, 50, 50]
cols = len(column_width)
color_data = [
	"000000", "0f0f0f", "1f0f0f", "0f1f0f", "0f0f1f", "1f1f0f", "0f1f1f", "1f0f1f" 
]

for key, item in pairs.items():
	epk_name = key
	kag_name = item

	print(f"{epk_name} - {kag_name} begin.")

	epk_filename = os.path.join(epk_ext_dir, f"{epk_name}.txt")
	epk_file = open(epk_filename, "r", encoding = "utf-8")
	epk_data_lines = [epk_data_line.rstrip('\n') for epk_data_line in epk_file.readlines()]
	epk_data_ids = []
	epk_data_labels = []
	epk_data_texts = []
	for epk_data_line in epk_data_lines[2:]:
		epk_data = epk_data_line.split("::")
		epk_data_ids.append(epk_data[0])
		epk_data_labels.append(epk_data[1])
		epk_data_texts.append(epk_data[2])
	epk_file.close()
	epk_data_texts_len = len(epk_data_texts)

	kr_orig_filename = os.path.join(kor_ks_dir, f"{kag_name}.txt")
	kr_orig_texts = None
	if os.path.isfile(kr_orig_filename):
		kr_orig_file = open(kr_orig_filename, "r", encoding = "utf-8")
		kr_orig_texts = [line.rstrip('\n') for line in kr_orig_file.readlines()]
		kr_orig_file.close()
	else:
		kr_orig_texts = []
	kr_orig_texts_len = len(kr_orig_texts)

	sheet_data = [
		["", kag_name, epk_name, epk_data_lines[0], epk_data_lines[1]],
		["", "", "일본어 원문", "적용할 번역", "기존 번역", "번역 교정용", "메모1", "메모2"]
	]

	sheet: openpyxl.worksheet.worksheet.Worksheet
	is_story_kagname = kr_utils.is_story_kagname(kag_name)
	if is_story_kagname:
		sheet = story_workbook.create_sheet(kag_name)
		total_sheet = story_workbook["Sheet"]
		story_index += 1
		total_index = story_index
	else:
		sheet = other_workbook.create_sheet(kag_name)
		total_sheet = other_workbook["Sheet"]
		other_index += 1
		total_index = other_index
	
	total_cell_index = f"{openpyxl.utils.get_column_letter(1)}{total_index}"
	total_cell = total_sheet[total_cell_index]
	total_cell.value = f"=HYPERLINK(\"#{kag_name}!A1\",\"{kag_name}\")"
	total_cell.style = "Hyperlink"
	
	for column in range(cols):
		sheet.column_dimensions[openpyxl.utils.get_column_letter(column + 1)].width = column_width[column]
	
	rows = max(len(epk_data_texts), len(kr_orig_texts))
	cols = 8

	for row_index in range(rows):
		sheet_data_row = []

		if epk_data_texts_len > row_index:
			sheet_data_row.append(epk_data_ids[row_index])
		else: sheet_data_row.append("")

		if epk_data_texts_len > row_index:
			sheet_data_row.append(epk_data_labels[row_index])
		else: sheet_data_row.append("")

		if epk_data_texts_len > row_index:
			sheet_data_row.append(epk_data_texts[row_index])
		else: sheet_data_row.append("")

		sheet_data_row.append("")

		if kr_orig_texts_len > row_index:
			sheet_data_row.append(kr_orig_texts[row_index])
		else: sheet_data_row.append("")

		sheet_data.append(sheet_data_row)
	
	for row_index, sheet_data_row in enumerate(sheet_data):
		sheet.append(sheet_data_row)
		# if row_index >= 2:
		# 	sheet.row_dimensions[row_index].height = None
		for column_index in range(cols):
			total_cell_index = f"{openpyxl.utils.get_column_letter(column_index + 1)}{row_index + 3}"
			sheet[total_cell_index].fill = openpyxl.styles.PatternFill(
				fill_type = "solid",
				fgColor = openpyxl.styles.colors.Color(color_data[column_index])
			)
			# if column_index >= 2:
			# 	sheet[cell_index].alignment = openpyxl.styles.Alignment(wrap_text=True)
			sheet[total_cell_index].font = openpyxl.styles.Font(
				color = openpyxl.styles.colors.WHITE
			)
	
	print(f"{epk_name} - {kag_name} - {"story" if is_story_kagname else "other"} end.")

story_workbook.save("story.xlsx")
other_workbook.save("other.xlsx")