nums = list(map(int, input("숫자 10개를 띄어쓰기로 구분하여 입력하세요: ").split()))

nums.remove(min(nums))

nums.remove(max(nums))

print("최저값과 최고값 제외한 합:", sum(nums))