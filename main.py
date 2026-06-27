# 输入URL
input_url="http://example.com///path///hallo"
# 是否使用HTTPS
https = True
# 输出是否添加尾部/
ending = False


url = input_url.split("/")
output_url = "http"+("s" if https else "") + ("://" + "/".join([s for s in (url if not url[0].startswith("http") else url[1:]) if s])) + ("/" if ending else "")
print(output_url)