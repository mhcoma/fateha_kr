import datetime
import os

import kr_utils

today_text = datetime.datetime.now().strftime("%y%m%d")
output_filename = f"{today_text} backup.zip"
output_filename_full = os.path.join("translation sheets backup", output_filename)
src_dirname = "translation sheets"

kr_utils.zip(output_filename_full, src_dirname)