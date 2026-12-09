"""Assistente de chat local do ARA OS (5.0).

Usado quando o ChatterBot não está instalado: responde comandos do
sistema (!status, !processos, !executar, !limpar_temp, !rede, !ajuda)
e saudações/perguntas comuns em pt-BR, sem baixar corpus, sem criar
banco de dados e sem dependências além de psutil.

Interface compatível com o ChatterBot para a rota /chat:
``get_response(mensagem)`` devolve um objeto com o atributo ``.text``
(e ``str()`` dele também é o texto).
"""

try:
    from .command_handlers import CommandHandler
except ImportError:  # executado como script dentro de ara/core/
    from command_handlers import CommandHandler


class _Reply:
    """Resposta do assistente local (imita o Statement do ChatterBot)."""

    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.text


class FallbackChat:
    """Chat local sem dependências externas."""

    def __init__(self):
        self.commands = CommandHandler()
        self._rules = [
            (("olá", "ola", "oi", "bom dia", "boa tarde", "boa noite", "hey", "eae"),
             "Olá! Sou a ARA, sua assistente de sistema. Como posso ajudar? "
             "Digite !ajuda para ver o que eu sei fazer."),
            (("quem é você", "quem es voce", "seu nome", "quem é a ara"),
             "Sou a ARA, a assistente do ARA OS. Posso mostrar o status do "
             "sistema, listar processos e até executar código Python. "
             "Digite !ajuda para ver os comandos."),
            (("obrigad", "valeu", "brigad"),
             "Por nada! Precisando, é só chamar."),
            (("tchau", "adeus", "até mais", "flw"),
             "Até mais! O ARA OS continua por aqui."),
            (("ajuda", "help", "comandos", "o que você sabe", "o que voce sabe"),
             "Comandos disponíveis:\n"
             "!status - Status do sistema\n"
             "!processos - Lista processos\n"
             "!executar [código] - Executa código Python\n"
             "!limpar_temp - Limpa arquivos temporários\n"
             "!rede - Mostra uso de rede\n"
             "!ajuda - Mostra esta mensagem"),
            (("como está o sistema", "como esta o sistema", "como vai o sistema",
              "status do sistema", "uso de cpu", "uso de memória", "uso de memoria"),
             None),  # -> comando status
            (("quais processos", "processos rodando", "processos ativos",
              "lista de processos", "processos"),
             None),  # -> comando processos
            (("uso de rede", "rede", "internet"),
             None),  # -> comando rede
            (("limpar tempor", "limpeza", "arquivos tempor"),
             None),  # -> comando limpar_temp
        ]
        self._command_for_rule = {
            5: "status",
            6: "processos",
            7: "rede",
            8: "limpar_temp",
        }

    def get_response(self, message):
        text = (message or "").strip()
        if not text:
            return _Reply("Digite alguma coisa para conversarmos. "
                          "!ajuda mostra os comandos do sistema.")
        if text.startswith("!"):
            return _Reply(self.commands.handle_command(text[1:].strip()))

        low = text.lower()
        for i, (keywords, reply) in enumerate(self._rules):
            if any(k in low for k in keywords):
                if reply is None:
                    return _Reply(self.commands.handle_command(
                        self._command_for_rule[i]))
                return _Reply(reply)
        return _Reply("Desculpe, não entendi. Pode reformular? "
                      "Digite !ajuda para ver os comandos do sistema.")
