"""Atualiza o bloco PULSO do README a cada 6 h (GitHub Actions)."""
import datetime, random, re

LINHAS = [
    "varredura concluída. nenhuma chave vazada.",
    "maratona rodando. 0 tarefas sem prova.",
    "cache quente. tokens sob controle.",
    "nós sincronizados. ninguém viu nada.",
    "checkpoint gravado. memória intacta.",
    "sinal estável. canal criptografado.",
]
agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
bloco = (f"```console\n$ ./pulso\n[{agora:%d/%m %H:%M} BRT] {random.choice(LINHAS)}\n"
         f"último sinal: {agora:%Y-%m-%d %H:%M}  ·  uptime: contínuo\n```")
txt = open("README.md", encoding="utf-8").read()
txt = re.sub(r"<!--PULSO-->.*?<!--/PULSO-->", f"<!--PULSO-->\n{bloco}\n<!--/PULSO-->", txt, flags=re.S)
open("README.md", "w", encoding="utf-8").write(txt)
# o banner também recebe o último sinal
svg = open("assets/banner.svg", encoding="utf-8").read()
svg = re.sub(r"ÚLTIMO SINAL: [^<]*", f"ÚLTIMO SINAL: {agora:%d/%m %H:%M} BRT", svg)
open("assets/banner.svg", "w", encoding="utf-8").write(svg)
print(bloco)
