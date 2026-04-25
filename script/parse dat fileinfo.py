import os
import json

import kr_utils

fi_names = [
	"etc",
	"ex_pack",
	"ex_pack2"
]

fi_dicts = dict()

for fi_name in fi_names:
	fi_filename = os.path.join("dat ext", f"fileinfo_{fi_name}.txt")
	fi_file = open(fi_filename, "r", encoding = "utf-8")
	fi_lines = fi_file.readlines()
	fi_file.close()

	fi_dict = dict()

	for index, fi_line in enumerate(fi_lines):
		fi_data = fi_line.split("::")
		filename_with_ext = f"{fi_data[0]}.{fi_data[1]}"

		curr = dict()
		curr['filename'] = fi_data[0]
		curr['ext'] = fi_data[1]
		curr['origin'] = fi_data[2]
		curr['begin'] = int(fi_data[3])
		curr['length'] = int(fi_data[4])
		curr['md5'] = fi_data[5]
		curr['unknown1'] = fi_data[6]
		curr['unknown2'] = fi_data[7]
		curr['unknown3'] = fi_data[8]
		curr['unknown4'] = fi_data[9]
		curr['index'] = index

		fi_dict[filename_with_ext] = curr
	fi_dicts[fi_name] = fi_dict

fi_index_file = open(kr_utils.fi_list_filename, "w+", encoding = "utf-8")
json.dump(fi_dicts, fi_index_file, indent = '\t', ensure_ascii = False)
fi_index_file.close()