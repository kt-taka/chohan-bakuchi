import random

random.seed(42)

def game():
    print("丁半賭博ゲームを始めます！")
    money = 1000
    print(f"プレイヤーの所持金：{money}円")

    # 整数を標準入力で受け取る（再入力ループ）
    while True:
        kakekin_input = input("いくらかけますか？ ⇒ ")
        try:
            kakekin = int(kakekin_input)
            if kakekin <= 0:
                raise ValueError("掛け金は正の整数である必要があります")
            if kakekin > money:
                raise ValueError(f"掛け金は所持金（{money}円）の範囲内である必要があります")
            break  # 有効な入力が得られたらループを抜ける
        except ValueError as e:
            # int()の変換エラーの場合
            error_msg = str(e)
            if "invalid literal" in error_msg or "could not convert" in error_msg:
                print("エラー: 数値を入力してください")
            else:
                print(f"エラー: {e}")

    

    chohan = int(input("丁か半か？（丁：0，半：1） ⇒ "))
    
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    dice3 = random.randint(1, 6)

    result_chohan = (dice1 + dice2 + dice3) % 2

    print(f"サイコロの目: {dice1}, {dice2}, {dice3} ⇒ {result_chohan}")

    if result_chohan == chohan:
        print(f"あなたの勝ち！賞金は{kakekin}円")
        money += kakekin
    else:
        print(f"あなたの負け！賞金は{kakekin}円")
        money -= kakekin

    print(f"プレイヤーの所持金: {money}円")
    
    choice = int(input("続けますか？（はい：0，いいえ：1） ⇒ "))

    if choice == 0:
        game()

    else:
        print(f"最終所持金は{money}円でした。")
        print("丁半賭博ゲームを終わります。")

        return


if __name__ == "__main__":

    game()