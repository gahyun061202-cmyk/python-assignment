price_input = input("물품 가격들을 ; 으로 구분하여 입력하세요: ")
price_list = list(map(int, filter(None, price_input.split(";"))))  # 빈 문자열 걸러냄
price_list.sort(reverse=True)
for price in price_list:
    print(f"{price:>9}\n")
    