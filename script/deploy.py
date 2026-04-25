import datetime
import os
import tomllib

import kr_utils

config_filename = "deploy config.toml"
cofnig_file = open(config_filename, "rb")
config_data = tomllib.load(cofnig_file)

readme_text = f"""{config_data['title']} {config_data['version']}
{config_data['text1']}
{config_data['text2']}
{config_data['text3']}
"""

output_dirname = "output"

readme_filename = os.path.join(output_dirname, "README.txt")
readme_file = open(readme_filename, "w+", encoding = "utf-8")
readme_file.write(readme_text)
readme_file.close()

copy_filename_pairs = [
	("patch00m.bin", "obb"),
	("patch00d.bin", "obb"),
	("mge00.bin", "obb"),
	("mge01.bin", "obb"),
	("boot.dat", "")
]

print("move begin.")
for copy_filename_pair in copy_filename_pairs:
	print(f"\t{copy_filename_pair[0]} move begin.")
	dest_filename = os.path.join(output_dirname, copy_filename_pair[1], copy_filename_pair[0])
	src_filename = copy_filename_pair[0]
	kr_utils.mkdir(os.path.join(output_dirname, "obb"))
	kr_utils.mvfile(src_filename, dest_filename)
print("move end.")

today_text = datetime.datetime.now().strftime("%y%m%d")
output_filename = f"FHA KR Patch {today_text} {config_data['type']} {config_data['version']}.zip"

kr_utils.zip(output_filename, output_dirname)