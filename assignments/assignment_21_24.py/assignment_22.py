chars = []
for i in range(4):
    c = input(f"문자 {i+1}개를 입력하세요: ")
    chars.append(c)

result = "/".join(chars)
print(result)