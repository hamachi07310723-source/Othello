square = {1:"１",2:"２",3:"３",4:"４",5:"５",6:" ○",7:" ●",8:"８",9:"９",10:" ●",11:" ○",12:"12",13:"13",14:"14",15:"15",16:"16"}
def board():
    print(" " + square[1] + " | " + square[2] +" | " + square[3]+" | " + square[4])
    print("----+----+----+----")
    print(" " + square[5] + " | " + square[6] +" | " + square[7]+" | " + square[8])
    print("----+----+----+----")
    print(" " + square[9] + " | " + square[10] +" | " + square[11]+" | " + square[12])
    print("----+----+----+----")
    print(" " + square[13] + " | " + square[14] +" | " + square[15]+" | " + square[16])

board()