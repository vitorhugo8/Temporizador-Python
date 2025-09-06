import time

def temporizador():
    t = 0  
    ligado = False  
    
    while True:
        comando = input("Deseja iniciar o temporizador? \n1 - Sim, 2 - Não, 3 - Sair: ")
        
        if comando == '1':  
            if not ligado:
                print("Temporizador iniciado!")
                ligado = True
                while ligado: 
                    time.sleep(1)  
                    t += 1  
                    print(f"Tempo: {t} segundos", end="\r")
                    
        elif comando == '2':  
            if ligado:
                print(f"Temporizador parado em {t} segundos.")
                ligado = False
            else:
                print("Temporizador não está em execução.")
                
        elif comando == '3':  
            print("Saindo do temporizador...")
            break
        
        else:
            print("Comando inválido. Tente novamente.")

temporizador()
