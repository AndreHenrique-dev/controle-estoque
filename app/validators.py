def is_float(num):
    while True:
        try:
            num = num.strip()
            num = float(num.replace(',','.'))
        
            if num <= 0:
                raise ValueError
            
            return num
        except ValueError:
            print()
            print("Entrada invalida!")
            num = input("Digite novamente: ")
        
def is_int(num):
    while True:
        try:
            num = int(num.replace(' ',''))
           
            if num < 0:
                raise ValueError
            
            return num
        except ValueError:
            print()
            print("Entrada invalida!")
            num = input("Digite novamente: ")
    
def max_len(string, limit):
    while True:
        string = string.strip()
        if len(string) != 5:
            print(f"Entrada invalida! O Código precisa ter {limit} caracteres.")
            string = input("Digite novamente: ")
        else:
            return string
