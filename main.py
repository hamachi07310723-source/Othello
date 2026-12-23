square = {1:"１",2:"２",3:"３",4:"４",5:"５",6:"6",7:" 7",8:"８",9:"９",10:"10",11:"11",12:"12",13:"13",14:"14",15:" ○",16:" ●",17:"17",18:"18",19:"19",20:"20",21:" ●",22:" ○",23:"23",24:"24",25:"25",26:"26",27:"27",28:"28",29:"29",30:"30",31:"31",32:"32",33:"33",34:"34",35:"35",36:"36"}
def board():
    print(" " + square[1] + " | " + square[2] +" | " + square[3]+" | " + square[4]+" | " + square[5] + " | " + square[6])
    print("----+----+----+----+----+----")
    print(" " + square[7] + " | " + square[8] +" | " + square[9]+" | " + square[10]+" | " + square[11]+" | " + square[12])
    print("----+----+----+----+----+----")
    print(" " + square[13] + " | " + square[14] +" | " + square[15]+" | " + square[16]+" | " + square[17]+" | " + square[18])
    print("----+----+----+----+----+----")
    print(" " + square[19] + " | " + square[20] +" | " + square[21]+" | " + square[22]+" | " + square[23]+" | " + square[24])
    print("----+----+----+----+----+----")
    print(" " + square[25] + " | " + square[26] +" | " + square[27]+" | " + square[28]+" | " + square[29]+" | " + square[30])
    print("----+----+----+----+----+----")
    print(" " + square[31] + " | " + square[32] +" | " + square[33]+" | " + square[34]+" | " + square[35]+" | " + square[36])
board()

copy = {1:"１",2:"２",3:"３",4:"４",5:"５",6:"6",7:" 7",8:"８",9:"９",10:"10",11:"11",12:"12",13:"13",14:"14",15:" ○",16:" ●",17:"17",18:"18",19:"19",20:"20",21:" ●",22:" ○",23:"23",24:"24",25:"25",26:"26",27:"27",28:"28",29:"29",30:"30",31:"31",32:"32",33:"33",34:"34",35:"35",36:"36"}

#上は-6 下は+6
#~~~方針~~~
#石を置いてから各方向でジャッジを行う
#進行方向を染める→染める→染められないならオールキャンセル
#置いた結果変わらないなら置き直し(置くことができなかった)

#各方向
def direction():
    if square[n - 7] == " ○":
        square[n - 7] = " ●"
        if square[n - 14] == str(n-14):
            square[n - 7] = " ○"
        elif square[n - 14] == " ○":
            square[n - 14] = " ●"
            if square[n - 21] == str(n-21):
                square[n - 14] = " ○"
                square[n - 7] = " ○"
            elif square[n - 21] == " ○":
                square[n - 21] = " ●"
                if square[n - 28] == str(n-28):
                    square[n - 21] = " ○"
                    square[n - 14] = " ○"
                    square[n - 7] = " ○"
                elif square[n - 28] == " ○":
                    square[n - 28] = " ●"
                    if square[n - 35] == str(n-35):
                        square[n - 28] = " ○"
                        square[n - 21] = " ○"
                        square[n - 14] = " ○"
                        square[n - 7] = " ○"


#右方向について
while square == copy:
    n = int(input("●の番です"))

    if square[n - 7] == " ○":
        square[n - 7] = " ●"
        if square[n - 14] == str(n-14):
            square[n - 7] = " ○"
        elif square[n - 14] == " ○":
            square[n - 14] = " ●"
            if square[n - 21] == str(n-21):
                square[n - 14] = " ○"
                square[n - 7] = " ○"
            elif square[n - 21] == " ○":
                square[n - 21] = " ●"
                if square[n - 28] == str(n-28):
                    square[n - 21] = " ○"
                    square[n - 14] = " ○"
                    square[n - 7] = " ○"
                elif square[n - 28] == " ○":
                    square[n - 28] = " ●"
                    if square[n - 35] == str(n-35):
                        square[n - 28] = " ○"
                        square[n - 21] = " ○"
                        square[n - 14] = " ○"
                        square[n - 7] = " ○"




    if square[n - 6] == " ○":
        square[n - 6] = " ●"
        if square[n - 12] == str(n-12):
            square[n - 6] = " ○"
        elif square[n - 12] == " ○":
            square[n - 12] = " ●"
            if square[n - 18] == str(n-18):
                square[n - 12] = " ○"
                square[n - 6] = " ○"
            elif square[n - 18] == " ○":
                square[n - 18] = " ●"
                if square[n - 24] == str(n-24):
                    square[n - 18] = " ○"
                    square[n - 12] = " ○"
                    square[n - 6] = " ○"
                elif square[n - 24] == " ○":
                    square[n - 24] = " ●"
                    if square[n - 30] == str(n-30):
                        square[n - 24] = " ○"
                        square[n - 18] = " ○"
                        square[n - 12] = " ○"
                        square[n - 6] = " ○"

    if square[n - 5] == " ○":
        square[n - 5] = " ●"
        if square[n - 10] == str(n-10):
            square[n - 5] = " ○"
        elif square[n - 10] == " ○":
            square[n - 10] = " ●"
            if square[n - 15] == str(n-15):
                square[n - 10] = " ○"
                square[n - 5] = " ○"
            elif square[n - 15] == " ○":
                square[n - 15] = " ●"
                if square[n - 20] == str(n-20):
                    square[n - 15] = " ○"
                    square[n - 10] = " ○"
                    square[n - 5] = " ○"
                elif square[n - 20] == " ○":
                    square[n - 20] = " ●"
                    if square[n - 25] == str(n-25):
                        square[n - 20] = " ○"
                        square[n - 15] = " ○"
                        square[n - 10] = " ○"
                        square[n - 5] = " ○"

    if square[n - 1] == " ○":
        square[n - 1] = " ●"
        if square[n - 2] == str(n-2):
            square[n - 1] = " ○"
        elif square[n - 2] == " ○":
            square[n - 2] = " ●"
            if square[n - 3] == str(n-3):
                square[n - 2] = " ○"
                square[n - 1] = " ○"
            elif square[n - 3] == " ○":
                square[n - 3] = " ●"
                if square[n - 4] == str(n-4):
                    square[n - 3] = " ○"
                    square[n - 2] = " ○"
                    square[n - 1] = " ○"
                elif square[n - 4] == " ○":
                    square[n - 4] = " ●"
                    if square[n - 5] == str(n-5):
                        square[n - 4] = " ○"
                        square[n - 3] = " ○"
                        square[n - 2] = " ○"
                        square[n - 1] = " ○"

    if square[n + 1] == " ○":
        square[n + 1] = " ●"
        if square[n + 2] == str(n + 2):
            square[n + 1] = " ○"
        elif square[n + 2] == " ○":
            square[n + 2] = " ●"
            if square[n + 3] == str(n+3):
                square[n + 2] = " ○"
                square[n + 1] = " ○"
            elif square[n + 3] == " ○":
                square[n + 3] = " ●"
                if square[n + 4] == str(n+4):
                    square[n + 3] = " ○"
                    square[n + 2] = " ○"
                    square[n + 1] = " ○"
                elif square[n + 4] == " ○":
                    square[n + 4] = " ●"
                    if square[n + 5] == str(n+5):
                        square[n + 4] = " ○"
                        square[n + 3] = " ○"
                        square[n + 2] = " ○"
                        square[n + 1] = " ○"

    if square[n + 5] == " ○":
        square[n + 5] = " ●"
        if square[n + 10] == str(n+10):
            square[n + 5] = " ○"
        elif square[n + 10] == " ○":
            square[n + 10] = " ●"
            if square[n + 15] == str(n+15):
                square[n + 10] = " ○"
                square[n + 5] = " ○"
            elif square[n + 15] == " ○":
                square[n + 15] = " ●"
                if square[n + 20] == str(n+20):
                    square[n + 15] = " ○"
                    square[n + 10] = " ○"
                    square[n + 5] = " ○"
                elif square[n + 20] == " ○":
                    square[n + 20] = " ●"
                    if square[n + 25] == str(n+25):
                        square[n + 20] = " ○"
                        square[n + 15] = " ○"
                        square[n + 10] = " ○"
                        square[n + 5] = " ○"

    if square[n + 6] == " ○":
        square[n + 6] = " ●"
        if square[n + 12] == str(n+12):
            square[n + 6] = " ○"
        elif square[n + 12] == " ○":
            square[n + 12] = " ●"
            if square[n + 18] == str(n+18):
                square[n + 12] = " ○"
                square[n + 6] = " ○"
            elif square[n + 18] == " ○":
                square[n + 18] = " ●"
                if square[n + 24] == str(n+24):
                    square[n + 18] = " ○"
                    square[n + 12] = " ○"
                    square[n + 6] = " ○"
                elif square[n + 24] == " ○":
                    square[n + 24] = " ●"
                    if square[n + 30] == str(n+30):
                        square[n + 24] = " ○"
                        square[n + 18] = " ○"
                        square[n + 12] = " ○"
                        square[n + 6] = " ○"

    if square[n + 7] == " ○":
        square[n + 7] = " ●"
        if square[n + 14] == str(n+14):
            square[n + 7] = " ○"
        elif square[n + 14] == " ○":
            square[n + 14] = " ●"
            if square[n + 21] == str(n+21):
                square[n + 14] = " ○"
                square[n + 7] = " ○"
            elif square[n + 21] == " ○":
                square[n + 21] = " ●"
                if square[n + 28] == str(n+28):
                    square[n + 21] = " ○"
                    square[n + 14] = " ○"
                    square[n + 7] = " ○"
                elif square[n + 28] == " ○":
                    square[n + 28] = " ●"
                    if square[n + 35] == str(n+35):
                        square[n + 28] = " ○"
                        square[n + 21] = " ○"
                        square[n + 14] = " ○"
                        square[n + 7] = " ○"

    if square != copy:
        square[n] = " ●"
        copy[:] = square
        board()
        break



n = int(input("⚪︎の番です"))



if square[n - 7] == " ●":
    square[n - 7] = "⚪︎"

if square[n - 6] == " ●":
    square[n - 6] = "⚪︎"

if square[n - 5] == " ●":
    square[n - 5] = "⚪︎"

if square[n - 1] == " ●":
    square[n - 1] = "⚪︎"

if square[n + 1] == " ●":
    square[n + 1] = "⚪︎"

if square[n + 5] == " ●":
    square[n + 5] = "⚪︎"

if square[n + 6] == " ●":
    square[n + 6] = "⚪︎"

if square[n + 7] == " ●":
    square[n + 7] = "⚪︎"

square[n] = "⚪︎"

board()
