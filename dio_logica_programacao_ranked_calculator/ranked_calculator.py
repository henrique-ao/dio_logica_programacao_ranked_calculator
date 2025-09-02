

def getValuesFromInput(textToPresent:str) -> int:
    while True:
        try:
            strOfInput = input(f"Quantas {textToPresent} o Herói teve?\n")
            num = int(strOfInput)
            break
        except ValueError:
            print("Necessáriamente, precisar ser um número, poderias escrever novamente")
    return num

def calculateVictoryBalance (wins: int, loses: int) -> int:
    return wins - loses

def findLevelOfHero(victoryBalance: int) -> str:
    winsValuesForLevel = {
        10: "Ferro",
        20: "Bronze",
        50: "Prata",
        80: "Ouro",
        90: "Diamante",
        100: "Lendário"
    }

    for key,value in winsValuesForLevel.items():
        if victoryBalance <= key:
            return value
    
    return "Imortal"    

wins = getValuesFromInput("vitórias")

loses = getValuesFromInput("derrotas")

victoryBalance = calculateVictoryBalance(wins, loses)

level = findLevelOfHero(victoryBalance)

print(f"O Herói tem de saldo de {victoryBalance} está no nível {level}")