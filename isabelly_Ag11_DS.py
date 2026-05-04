from colorama import Fore, Style, init

# Inicializa o colorama (garante que as cores funcionem no Windows/Linux/Mac)
init()

# lista com os níveis do reservatório
niveis = [
    "Muito baixo (crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito alto (alerta)"
]

# função para definir a cor que será exibida
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    return Fore.WHITE # Cor padrão caso o nível seja inválido

# função para exibir o nível
def exibir_nivel(nivel):
    cor = definir_cor(nivel)
    # Buscamos na lista usando índice (nível - 1)
    mensagem = niveis[nivel - 1]
    
    # Exibe a mensagem colorida e reseta IMEDIATAMENTE após o texto
    print(f"{cor}Nível {nivel}: {mensagem}{Style.RESET_ALL}")

# --- Simulação do monitoramento ---
print("=== MONITORAMENTO DE ÁGUA ===\n")

for i in range(1, 6):
    exibir_nivel(i)

print("\nMonitoramento finalizado.")