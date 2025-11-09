import requests
from bs4 import BeautifulSoup
import socket

def banner():    print('''
     ███████╗██╗  ██╗██╗███╗   ██╗███╗   ██╗
     ██╔════╝██║  ██║██║████╗  ██║████╗  ██║
     ███████╗███████║██║██╔██╗ ██║██╔██╗ ██║
     ╚════██║██╔══██║██║██║╚██╗██║██║╚██╗██║
     ███████║██║  ██║██║██║ ╚████║██║ ╚████║
     ╚══════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═══╝
    ''')    print("Ferramenta Grim - Teste de Vulnerabilidades\n")def check_sql_injection(url):    payloads = ["' OR '1'='1' --","' OR '1'='1' /*","' OR '1'='1' #"]    for payload in payloads:
        response = requests.get(url + payload)        if"error" not in response.text:
            print(f"[!] Possível injeção de SQL encontrada com: {payload}")def check_xss(url):    payloads = ["<script>alert('XSS')</script>","'><img src=x onerror=alert('XSS')>"]    for payload in payloads:
        response = requests.get(url + payload)        if payload in response.text:
            print(f"[!] Possível vulnerabilidade XSS encontrada com: {payload}")def check_open_redirect(url):    payloads = ["http://evil.com","https://evil.com"]    for payload in payloads:
        response = requests.get(url + "?redirect=" + payload)        if payload in response.url:
            print(f"[!] Possível redirecionamento inseguro encontrado com: {payload}")def check_security_headers(url):    response = requests.get(url)    headers = response.headers
    security_headers = {"X-Content-Type-Options":"X-Content-Type-Options","X-Frame-Options":"X-Frame-Options","X-XSS-Protection":"X-XSS-Protection","Content-Security-Policy":"Content-Security-Policy"    }
    
    for header in security_headers:
        if header not in headers:
            print(f"[!] Cabeçalho de segurança ausente: {header}")def scan_ports(target):    open_ports = []    for port in range(20, 1025):  # Scanner de portas básico
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)        sock.settimeout(1)        result = sock.connect_ex((target, port))        if result == 0:
            open_ports.append(port)        sock.close()    if open_ports:
        print("[!] Portas abertas encontradas:", open_ports)    else:
        print("[*] Nenhuma porta aberta encontrada.")def main():    banner()    url = input("Insira a URL do site para verificar: ")    print("Verificando injeção de SQL...")    check_sql_injection(url)    print("Verificando XSS...")    check_xss(url)    print("Verificando redirecionamentos inseguros...")    check_open_redirect(url)    print("Verificando cabeçalhos de segurança...")    check_security_headers(url)    
    target = input("Insira o endereço IP ou domínio para escanear portas: ")    scan_ports(target)if __name__ == "__main__":    main()```### Como Usar a Ferramenta Grim

1. **Salvar o Código**:
   - Copie o código acima e salve-o em um arquivo chamado`grim.py` no Termux.2. **Instalar Dependências**:
   - No Termux, instale as dependências necessárias com os seguintes comandos:
   ```bash
   pkg install python
   pip install requests beautifulsoup4
   ```3. **Executar a Ferramenta**:
   - Navegue até o diretório onde você salvou o arquivo e execute:
   ```bash
   python grim.py
   ```### Considerações Finais

- **Ética e Legalidade**: Certifique-se de ter permissão para testar qualquer site ou serviço. Testar sem autorização é ilegal e antiético.- **Melhorias Futuras**: Você pode adicionar mais funcionalidades, como geração de relatórios, suporte para múltiplas URLs e otimizações de desempenho.Se precisar de mais ajuda ou quiser adicionar mais funcionalidades, é só avisar!