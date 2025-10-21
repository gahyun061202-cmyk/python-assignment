nums = list(map(int, input("숫자 5개를 띄어쓰기로 구분하여 입력하세요: ").split()))

for i, num in enumerate(nums, start=101):
    print(f"Index {i}: {num}")