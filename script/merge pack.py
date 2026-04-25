import os
import shutil

import kr_utils

kr_utils.merge_pack(["bin ext/patch00m", "repack/patch00m"], "patch00m")
kr_utils.merge_pack(["bin ext/mge00", "repack/mge00"], "mge00")
kr_utils.merge_pack(["bin ext/mge01", "repack/mge01"], "mge01")
# kr_utils.merge_pack(["boot ext/boot", "repack/boot"], "boot", "dat")