from random import randint, uniform 

class MathQuestion:
    __sumSymbol__ = "+"
    __lessSymbol__ = "-"
    __divideSymbol__ = "/"
    __multiplieSymbol__ = "*"

    __mathSymbols__ = [__sumSymbol__, __lessSymbol__, __divideSymbol__, __multiplieSymbol__]

    def __init__(self):
        pass

    def MathQuestion(self, numbers: list[int], symbols: list[str]) -> list["Question": str, "Result": int]:
        
        if not (self.__IsParametersValid__(numbers, symbols)):
            return

        # where the result will be stored
        resultString = ""
        for i, num in enumerate(numbers):
            if (i == 0):
                resultString += str(num) 
                continue
            resultString += " " + symbols[i-1] + " " + str(num)

        return {
            "Question": resultString,
            "Result": eval(resultString)
        }


    def GenerateNumbers(
            self,
            quantity: int, 
            minValue: float, 
            maxValue: float,
            CanReturnFloats: bool = False,
            decimalsQuantity: int | None = None,
            ) -> list[int]:
        
        numbers = []

        # returns an random float
        if (CanReturnFloats):
            if not (decimalsQuantity):
                print("Error: Decimal Quantity Not Declared!")
                return
            if (decimalsQuantity < 1):
                print("Error: Decimal Quantity Can't be <0!")
                return  

            for i in range(quantity):
                numbers += [round(uniform(minValue, maxValue), decimalsQuantity)]
            return numbers
            # round(uniform(minValue, maxValue), decimalsQuantity)

        # returns an rand integer
        for i in range(quantity):
            numbers += [randint(minValue, maxValue)]
        return numbers

    def GenerateSymbols(
            self, 
            quantity: int,
            symbolsToUse: list[str] = None,
            ):
        # if symbols on parameter is valid
        if (quantity < 1):
            print("Error: Quantity should be >0")
            return
        
        symbols = []

        # if not declared then use all symbols
        if not (symbolsToUse):
            for i in range(quantity):
                symbols += [self.__mathSymbols__[randint(0, len(self.__mathSymbols__) -1 )]]
            return symbols
       
        # if symbol is valid
        if not (self.__IsSymbolsValid(symbolsToUse)):
            print("Error: Symbol used not valid")
            return

        for i in range(quantity):
            symbols += [symbolsToUse[randint(0, len(symbolsToUse) -1 )]]
        
        return symbols
    


    # verify if is parametrs valid
    def __IsParametersValid__(self, numbers: list[int], symbols: list[str]):
        if not (len(numbers) == len(symbols) + 1):
            print("Error: " + "len(numbers) != len(symbols) + 1")
            return False
        
        for number in numbers:
            print()
            if not (type(number) is int) and not (type(number) is float):
                print("Error: One Or More Of Numbers Parameters is not int or float")
                return False

     
        if not (self.__IsSymbolsValid(symbols)):
            return False
            
        
        return True
    
    def __IsSymbolsValid(self, symbols: list[str]):
        for symbol in symbols:
            if not (symbol in self.__mathSymbols__):
                return False
        return True
