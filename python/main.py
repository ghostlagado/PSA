import getpass
from services.analyzer import PasswordAnalyzer
from ui.cli import render_result
from utils.config import EXIT_WORDS, clear

analyzer = PasswordAnalyzer()

def main():
    while True:
        clear()

        pwd = getpass.getpass("Digite a senha para analisar ou pressione Ctrl+C para sair: ")
        
        result = analyzer.make_score(pwd)
        render_result(result)
        res = input("Deseja tantar novamente? Pressione Enter para continuar ou Ctrl+C para sair...")
        if res.lower() in EXIT_WORDS: print("Byeee <3"); break

if __name__ == "__main__": main()
