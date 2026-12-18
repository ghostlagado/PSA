import getpass
from services.analyzer import PasswordAnalyzer
from ui.cli import render_result

analyzer = PasswordAnalyzer()

def main():
    pwd = getpass.getpass("Digite a senha para analisar: ")
    
    result = analyzer.make_score(pwd)
    render_result(result)

if __name__ == "__main__": main()
