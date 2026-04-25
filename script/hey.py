buffer = ""

def write_buffer(text: str = ""):
	global buffer
	buffer += f"{text}\n"

def save_buffer(filename: str):
	global buffer
	buffer_file = open(filename, "w+", encoding = "utf-8")
	buffer_file.write(buffer)

# filename = "D:/Fate KR Project/Fate HA/bin ext/pack00m/root/data/fuzz/release/root/resident/gui/layers/scene_h.gutb"
# gutb_filename = "D:/Fate KR Project/Fate HA/bin ext/pack00m/root/data/fuzz/release/root/resident/gui/layers/sysmessage_h.gutb"
gutb_filename = "D:/Fate KR Project/Fate HA/bin ext/pack00m/root/data/fuzz/release/root/resident/gui/components/_dummy_title_0.gutb"


gutb_file = open(gutb_filename, "rb")

gutb_type = gutb_file.read(4)

write_buffer(gutb_type)

size = int.from_bytes(gutb_file.read(4), "little")

write_buffer(size)
write_buffer()

while True:
	temp_byte = gutb_file.read(4)
	if not temp_byte:
		break
	temp = int.from_bytes(temp_byte, "little")
	write_buffer(temp)

save_buffer("test2.txt")
