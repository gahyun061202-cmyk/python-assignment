def main():
    nums = list(map(int, input("숫자 5개를 띄어쓰기로 구분하여 입력하세요: ").split()))
    
    char = input("문자 1개를 입력하세요: ")
    
    nums.append(char)
    
    print("최종 리스트:", nums)

if __name__ == "__main__":
    main()