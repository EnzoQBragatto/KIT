from pathlib import Path
import html

ROOT = Path(__file__).parent
def save(name, text):
    p = ROOT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + '\n', encoding='utf-8')

atalho1 = '''Você é meu assistente de estudos para desafios da DIO.
CONTEXTO: vou fornecer o enunciado de uma entrega real do bootcamp.
INSTRUÇÃO: transforme somente os requisitos fornecidos em tarefas pequenas.
OBJETIVO: organizar minha próxima sessão de estudos e evitar esquecer evidências.
FORMATO: tabela com ação, evidência e critério de conclusão; ao final, liste dúvidas.
Separe fatos do enunciado de sugestões suas. Não invente prazos nem disponibilidade.
Se faltar tempo disponível, apresente uma sequência sem horários.
ENTRADA VARIÁVEL: enunciado e, quando eu informar, tempo disponível e progresso atual.'''
atalho2 = '''Você é meu revisor de entregas da DIO.
CONTEXTO: vou fornecer os requisitos e os arquivos da minha entrega.
INSTRUÇÃO: compare cada requisito com uma evidência verificável.
OBJETIVO: identificar pendências antes da submissão.
FORMATO: tabela requisito | evidência | status | correção necessária.
Use os status atendido, pendente ou não verificado. Não confunda intenção com execução.
Não declare aprovação humana nem acesso público sem evidência.
Confira links e referências locais quando tiver acesso; caso contrário, marque não verificado.
Não envie mensagens nem publique conteúdo sem minha autorização explícita.
ENTRADA VARIÁVEL: enunciado, arquivos, links e restrições de publicação.'''
delegacao = '''OBJETIVO
Organizar e conferir minha entrega do desafio Meu Kit de IA da DIO.
CONTEXTO
Estou realizando este desafio e preciso de um kit reutilizável para estudos e revisão.
RECURSOS
Enunciado fornecido nesta conversa, kit digitalinnovationone/meu-kit-de-ia e os arquivos desta cópia.
LIMITES
Não inventar experiências, disponibilidade, clientes ou aprovação humana do resultado.
Não expor dados sensíveis. Não enviar mensagens nem alterar compromissos.
A publicação pública no GitHub EnzoQBragatto está autorizada no pedido inicial.
SUCESSO
Dois atalhos adaptados e testados, plano aprovado antes da execução, resultado conferido,
README preenchido e prints reais dos registros, com link público da minha cópia.
Antes de começar, mostre como pretende realizar essa tarefa.'''
plano = '''# Plano da tarefa delegada

## Tarefa real
Organizar a entrega deste desafio da DIO, a partir do enunciado enviado pelo usuário.

## Plano apresentado antes da execução
1. Converter os requisitos do desafio em um checklist de entrega.
2. Adaptar dois atalhos: planejamento de estudos e revisão de entregas.
3. Executar os atalhos com esta entrega como entrada e ajustar o que estiver ambíguo.
4. Conferir arquivos, evidências e dados expostos; registrar o resultado.
5. Publicar a cópia pública no GitHub autorizado pelo usuário.

## Checkpoint humano registrado na conversa
O usuário inicialmente selecionou outra tarefa por engano. A execução foi pausada.
Depois ele respondeu: “Eu cliquei errado, eu aprovo o plano rsrsrs”.
Essa aprovação aconteceu antes da execução dos atalhos e da criação da entrega personalizada.

## Limites da evidência
Este documento é um registro textual da conversa, não uma captura do chat.
O print associado mostra este registro aberto no navegador.
A autorização para publicar veio do pedido inicial. A aprovação do plano não equivale à revisão humana do resultado final.
'''
resultado = '''# Resultado da tarefa delegada

## Teste 1 — Planejar a sessão de estudos
Entrada: enunciado do desafio fornecido na conversa. Tempo disponível não informado.

| Ação | Evidência esperada | Critério de conclusão |
|---|---|---|
| Adaptar dois atalhos | arquivos em personalizados/ | contexto, limites e entradas variáveis explícitos |
| Registrar a delegação | delegacao.md | objetivo, contexto, recursos, limites e sucesso presentes |
| Conferir o plano | plano.md | aprovação humana registrada antes da execução |
| Executar e revisar | resultado.md e validacao.md | testes documentados e pendências identificadas |
| Preparar o README | seção Minha Entrega | textos preenchidos e prints referenciados |
| Publicar | endereço GitHub | repositório público e acessível |

Fatos: esses itens são exigidos pelo enunciado. Sugestão da IA: executá-los nessa ordem.
Não foi criada uma agenda com horários porque o usuário não informou disponibilidade.

## Ajuste do primeiro atalho
Versão inicial considerada: “Organize meus estudos para este desafio”.
Problema identificado na revisão: não delimitava fontes, tempo ou formato.
Versão final executada: exige evidência e critério de conclusão e proíbe inventar horários.
O teste acima usa a versão final; a versão inicial não é apresentada como uma interação separada.

## Teste 2 — Revisar a entrega
Entrada: requisitos do desafio e os arquivos personalizados deste repositório.

| Requisito | Evidência | Resultado da revisão |
|---|---|---|
| Dois atalhos adaptados | planejamento-estudos.md e revisao-entrega.md | atendido |
| Teste e ajuste | testes descritos neste documento | atendido |
| Delegação completa | delegacao.md | atendido |
| Plano conferido antes da execução | plano.md e resposta do usuário na conversa | atendido |
| Resultado conferido pela IA | validacao.md | atendido |
| Revisão humana do resultado final | leitura pelo usuário após a entrega | pendente |

## Ajuste do segundo atalho
O pedido genérico “Revise minha entrega” poderia confundir publicação planejada com realizada.
A versão final exige evidências e o status “não verificado” quando faltar acesso.
A existência pública do repositório é conferida separadamente após o envio.

## Uso e supervisão
O resultado foi usado para organizar e revisar esta própria entrega.
Não há alegação de uso recorrente anterior, economia de horas medida ou revisão humana final.
O usuário deve ler o README antes de submeter o link na plataforma da DIO.
'''
save('personalizados/planejamento-estudos.md', '# Atalho: planejar estudos\n\n```text\n'+atalho1+'\n```\n\nFixo: papel, regras e formato. Variável: enunciado, tempo disponível e progresso.')
save('personalizados/revisao-entrega.md', '# Atalho: revisar entrega\n\n```text\n'+atalho2+'\n```\n\nFixo: critérios e status. Variável: requisitos, arquivos, links e restrições.')
save('personalizados/delegacao.md', '# Delegação\n\n```text\n'+delegacao+'\n```')
save('registros/plano.md', plano)
save('registros/resultado.md', resultado)
save('registros/validacao.md', '''# Conferência do resultado

Revisão realizada pelo assistente sobre os arquivos produzidos.

- Enunciado convertido em ações com evidências e critérios de conclusão.
- Dois atalhos com instruções fixas e entradas variáveis documentadas.
- Testes executados sobre a tarefa real desta entrega, sem dados de empresa.
- Delegação inclui os cinco elementos e limites de autonomia.
- Plano aprovado pelo usuário na conversa antes da personalização.
- Nenhuma aprovação humana do resultado final foi presumida.
- Prints são capturas no navegador dos registros produzidos; não simulam conversas.
- Origem do kit preservada no README e nos arquivos originais.

A validação técnica de imagens, links locais e publicação está em verificacao-tecnica.json.
A revisão final do usuário acontece após receber o link, antes da submissão na DIO.
''')
original = (ROOT/'README.md').read_text(encoding='utf-8').split('## Minha Entrega')[0]
save('README.md', original + '''## Minha Entrega

### Minha Tarefa Real

Organizar e revisar esta entrega do bootcamp. A tarefa real foi transformar o enunciado em um checklist executável e conferir os materiais antes de publicar. O contexto usado é o próprio desafio enviado nesta conversa, sem dados de clientes ou de empresa.

### Meus Atalhos

Adaptei o [template de bom pedido](02-templates/01-bom-prompt.md) para planejamento de estudos e revisão de entregas. Papel, limites e formato ficam fixos; enunciado, arquivos e tempo disponível mudam a cada uso.

#### 1. Planejamento de estudos

```text
''' + atalho1 + '''
```

#### 2. Revisão de entregas

```text
''' + atalho2 + '''
```

Os [testes e ajustes](registros/resultado.md) usam esta entrega como entrada. Os atalhos finais também estão na pasta [personalizados](personalizados).

### Minha Delegação

Adaptação do [template de delegação](02-templates/03-delegacao.md):

```text
''' + delegacao + '''
```

### O Plano da IA

O plano foi apresentado ao usuário antes da execução. Depois de corrigir uma seleção acidental, ele aprovou explicitamente na conversa. Veja o [registro do plano e do checkpoint](registros/plano.md).

![Captura real do registro do plano no navegador](evidencias/plano.png)

### O Resultado

Foram produzidos dois atalhos, uma delegação estruturada, um checklist de ações e uma revisão por requisito. A IA conferiu os arquivos usando os critérios do enunciado; a revisão humana final fica para o usuário antes da submissão.

![Captura real do registro do resultado no navegador](evidencias/resultado.png)

Veja o [resultado dos testes](registros/resultado.md), a [conferência](registros/validacao.md) e a [verificação técnica](registros/verificacao-tecnica.json).

Os prints mostram os registros desta execução renderizados no navegador. Não são capturas da interface do chat; a aprovação é transcrita no registro, sem simular uma mensagem visual do usuário.

### Como Foi para Você

Nesta execução, um pedido amplo virou uma sequência com critérios de conclusão. O principal aprendizado demonstrado é pedir um plano, aprová-lo e revisar o resultado por evidências. Não foi medida economia de tempo nem alegado uso anterior dos atalhos. Este relato descreve a execução assistida; a avaliação pessoal final cabe ao usuário.

### Origem e reprodução

Kit original: [digitalinnovationone/meu-kit-de-ia](https://github.com/digitalinnovationone/meu-kit-de-ia), criado pelo Expert Bruno Lima para a DIO. Arquivos originais preservados; personalizações em pastas separadas e nesta seção. Referência consultada: commit `4f783373fa9809b1887254c33e7be49e82d0148b`.

A montagem foi feita pelo Codex com arquivos locais e GitHub CLI autenticado, sem instalação de ferramentas novas. Os atalhos podem ser copiados e usados no navegador. A submissão na plataforma DIO deve ser feita pelo usuário.
''')
for name, content in [('plano', plano), ('resultado', resultado)]:
    save(f'evidencias/{name}.html', '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Registro — '+name+'</title><style>body{margin:48px;background:#f3f6fa;color:#172638;font-family:Segoe UI,sans-serif}main{max-width:1100px;margin:auto;background:white;padding:40px;border-top:8px solid #187c82}h1{font-size:30px}pre{white-space:pre-wrap;font:18px/1.65 Segoe UI,sans-serif}footer{color:#526779;margin-top:24px}</style><main><h1>Meu Kit de IA · '+name.capitalize()+'</h1><pre>'+html.escape(content)+'</pre><footer>Registro da execução assistida · Captura deste documento no navegador</footer></main></html>')
print('Entrega e registros gerados.')
