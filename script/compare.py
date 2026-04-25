import filecmp

cmp = filecmp.dircmp(
	"bin ext/pack00m/root/data/kag",
	"bin ext/pack00m/root/data/kag2"
)
# cmp = filecmp.dircmp(
# 	"jp other txt",
# 	"kor other txt"
# )

cmp.report_full_closure()