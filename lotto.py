
# 로또 추첨기

import random

lotto = random.sample(range(1,46),7)

lotto.sort()

print('오늘의 번호:', *lotto[:6])

print(f'보너스 번호: \"{lotto[6]}\" !')

print("\n< 5000원어치 >")

for i in range(5):
    lottos = random.sample(range(1,46),6)
    lottos.sort()
    if lottos == lotto[:6]:
        print("1등!!! !!! !!!")
    print(*lottos)