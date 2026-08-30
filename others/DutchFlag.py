def dutch_flag(nums):
    cero = nums.count(0)
    uno = nums.count(1)
    dos = nums.count(2)
    
    for i in range(len(nums)):
        if i < cero:
            nums[i]=0
        elif i < cero + uno:
            nums[i] = 1
                
                
               
          

cases = [
    ([2, 0, 2, 1, 1, 0],[0, 0, 1, 1, 2, 2]), # del enunciando
    ([],[]), # minimo un solo elemento
    ([],[]), # minimo solo un color: ej, blanco
    ([],[]), # polo izq todo un mismo color
    ([],[]), # polo dere todo un mismo color
    ([],[]), # ya al revez orden completo 
    ([],[]), # mezcla pareja de los 3 colores 
]    

