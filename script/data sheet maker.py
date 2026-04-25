import os

import openpyxl
import openpyxl.worksheet.worksheet
import openpyxl.utils
import openpyxl.styles

import kr_utils

epk_ext_dirname = "epk ext/epk"
epk_ck_ext_dirname = "epk ext/epk ck"

total_index = 0

column_width = [5, 10, 100, 100, 100, 100, 50, 50]
cols = len(column_width)
color_data = [
	"000000", "0f0f0f", "1f0f0f", "0f1f0f", "0f0f1f", "1f1f0f", "0f1f1f", "1f0f1f" 
]

workbook = openpyxl.Workbook()

for data_epk_name in kr_utils.data_epk_names:
	epk_name = f"{data_epk_name}.txt"
	print(f"{data_epk_name} begin.")
	txt_filename = os.path.join(epk_ext_dirname, epk_name)
	txt_file = open(txt_filename, "r", encoding = "utf-8")
	epk_data_lines = [epk_line.rstrip('\n') for epk_line in txt_file.readlines()]
	txt_file.close()

	txt_ck_filename = os.path.join(epk_ck_ext_dirname, epk_name)
	txt_ck_file = open(txt_filename, "r", encoding = "utf-8")
	epk_ck_file = open(txt_ck_filename, "r", encoding = "utf-8")
	epk_ck_data_lines = [epk_ck_line.rstrip('\n') for epk_ck_line in epk_ck_file.readlines()]
	epk_ck_file.close()

	epk_header = epk_data_lines[0]
	epk_format = epk_data_lines[1]

	epk_format_tags = [epk_format_tag.split('=')[0] for epk_format_tag in epk_format.split("::")[:-1]]

	sheet: openpyxl.worksheet.worksheet.Worksheet = workbook.create_sheet(epk_name)
	for column in range(cols):
		sheet.column_dimensions[openpyxl.utils.get_column_letter(column + 1)].width = column_width[column]

	sheet_data = [
		["", data_epk_name, epk_header, epk_format],
		["index", "tag", "일본어 원문", "수정할 중문", "번역 교정용 1", "번역 교정용 2", "메모 1", "메모 2"]
	]

	for epk_line_index in range(2, len(epk_data_lines)):
		epk_elems = [epk_elem for epk_elem in epk_data_lines[epk_line_index].split("::")[:-1]]
		epk_ck_elems = [epk_ck_elem for epk_ck_elem in epk_ck_data_lines[epk_line_index].split("::")[:-1]]
		for epk_elem_index in range(len(epk_elems)):
			sheet_data_row = [epk_line_index, epk_format_tags[epk_elem_index], epk_elems[epk_elem_index], epk_ck_elems[epk_elem_index]]
			sheet_data.append(sheet_data_row)
	
	for row_index, sheet_data_row in enumerate(sheet_data):
		sheet.append(sheet_data_row)
		is_not_an_editable_line = sheet_data_row[2] == sheet_data_row[3]
		for column_index in range(cols):
			cell_index = f"{openpyxl.utils.get_column_letter(column_index + 1)}{row_index + 3}"
			sheet[cell_index].fill = openpyxl.styles.PatternFill(
				fill_type = "solid",
				fgColor = openpyxl.styles.colors.Color(color_data[0 if is_not_an_editable_line else column_index])
			)
			sheet[cell_index].font = openpyxl.styles.Font(
				color = "7f7f7f" if is_not_an_editable_line else "ffffff"
			)

	total_sheet = workbook["Sheet"]
	total_index += 1
	total_cell_index = f"{openpyxl.utils.get_column_letter(1)}{total_index}"
	total_cell = total_sheet[total_cell_index]
	total_cell.value = f"=HYPERLINK(\"#{data_epk_name}!A1\",\"{data_epk_name}\")"
	total_cell.style = "Hyperlink"

	print(f"{data_epk_name} end.")
workbook.save("data.xlsx")