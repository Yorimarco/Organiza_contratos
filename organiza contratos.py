import os
import shutil
from datetime import datetime

def organize_contracts_by_date(source_folder):
    """
    Organiza os contratos por data de vencimento e renomeia para facilitar
    """
    print("ORGANIZADOR DE CONTRATOS")
    print("="*50)
    
    # Mapeamento de meses
    month_names = {
        'F': 'JAN', 'G': 'FEV', 'H': 'MAR', 'J': 'ABR',
        'K': 'MAI', 'M': 'JUN', 'N': 'JUL', 'Q': 'AGO',
        'U': 'SET', 'V': 'OUT', 'X': 'NOV', 'Z': 'DEZ'
    }
    
    files = os.listdir(source_folder)
    contracts = []
    
    for file in files:
        if file.upper().startswith('WIN') and (file.endswith('.db') or file.endswith('.sqlite')):
            # Extrair código (ex: WINJ26)
            import re
            match = re.search(r'(WIN[A-Z]\d{2})', file.upper())
            if match:
                contract = match.group(1)
                month_letter = contract[-3]
                year = contract[-2:]
                
                if month_letter in month_names:
                    month_name = month_names[month_letter]
                    display = f"{contract} ({month_name}/20{year})"
                    contracts.append((contract, file, display))
    
    # Ordenar por data de vencimento
    contracts.sort()
    
    print("\nContratos encontrados em ordem cronológica:")
    for i, (contract, file, display) in enumerate(contracts, 1):
        print(f"{i:2d}. {display:20} → {file}")
    
    return contracts

if __name__ == "__main__":
    folder = input("Pasta com os arquivos: ").strip('"')
    organize_contracts_by_date(folder)