# Meu Kit de IA

Desafio de Projeto da [DIO](https://dio.me): monte o seu kit de IA para o dia a dia e delegue uma tarefa real, com você no comando.

O kit foi criado pelo Expert Bruno Lima com os prompts, templates, checklists e skills usados nas Aulas. Ele não é uma apostila: abra a pasta que resolve o seu problema, copie o modelo, adapte e use.

**Copie → adapte → teste → confira → melhore**

## Como Fazer o Desafio

Você não precisa instalar nada nem saber programar. Tudo acontece no navegador.

1. Clique em **Use this template**, depois em **Create a new repository**. Dê um nome simples, como `meu-kit-de-ia`, deixe **Public** e confirme.
2. Siga os passos abaixo com uma tarefa real da sua semana.
3. Preencha a seção [Minha Entrega](#minha-entrega) da sua cópia e entregue o link dela na DIO.

## Os Passos

1. **Escolha uma tarefa real.** Comece pelo trabalho que se repete na sua semana, como preparar uma reunião ou montar um relatório, e não pela ferramenta.
2. **Pegue um modelo.** Abra a pasta do kit que combina com a sua tarefa. Cada modelo tem um botão de copiar no canto.
3. **Adapte.** Troque o que está entre colchetes pelo seu contexto, objetivo, dados, limites e formato.
4. **Teste.** A primeira resposta é um ponto de partida. Ajuste até funcionar para a sua realidade.
5. **Delegue.** Com o [template de delegação](02-templates/03-delegacao.md), entregue a tarefa à IA. Peça o plano antes de ela começar, acompanhe e valide o resultado.
6. **Confira.** Provável não é o mesmo que verdadeiro. Revise com o [Pare, Confira, Use](03-checklists/01-pare-confira-use.md) antes de usar.

## O Que Tem no Kit

| Pasta | Para que serve |
|---|---|
| [01-prompts](01-prompts) | Pedidos prontos para adaptar: escrita, comunicação, pesquisa, comparação e preparação de reuniões |
| [02-templates](02-templates) | Estruturas para preencher: bom pedido, pesquisa e decisão, e delegação |
| [03-checklists](03-checklists) | Revisão de respostas, de textos e de tarefas delegadas |
| [04-skills](04-skills) | Como criar uma skill, e a Skill Preparador de Reuniões usada nas Aulas |
| [05-delegacao-e-automacao](05-delegacao-e-automacao) | Gatilhos de automação, supervisão e checkpoints |

## Os Frameworks das Aulas

- **Bom pedido:** contexto + instrução + objetivo + formato. Quanto menos a IA precisa adivinhar, melhor você consegue avaliar a resposta.
- **Pesquisa e decisão:** pergunta → pesquisa → critérios → comparação → você. Peça fontes quando precisar de informação externa. A decisão final é sua.
- **Segurança:** pare → confira → use. Valide fatos, números, datas, fontes e contexto.
- **Atalhos reutilizáveis:** criar → testar → ajustar → salvar. Separe as instruções fixas das informações que mudam a cada uso.
- **Delegação:** objetivo + contexto + recursos + limites + sucesso. Autonomia funciona melhor quando o resultado esperado está claro.
- **Supervisão:** definir → delegar → acompanhar → validar. Em tarefas maiores, confira o plano, acompanhe os checkpoints e valide o resultado.

> A IA pode ajudar você a escrever, pesquisar, organizar e executar. A responsabilidade pelo resultado continua sendo sua.

---

## Minha Entrega

### Minha Tarefa Real

Organizar e revisar esta entrega do bootcamp. A tarefa real foi transformar o enunciado em um checklist executável e conferir os materiais antes de publicar. O contexto usado é o próprio desafio enviado nesta conversa, sem dados de clientes ou de empresa.

### Meus Atalhos

Adaptei o [template de bom pedido](02-templates/01-bom-prompt.md) para planejamento de estudos e revisão de entregas. Papel, limites e formato ficam fixos; enunciado, arquivos e tempo disponível mudam a cada uso.

#### 1. Planejamento de estudos

```text
Você é meu assistente de estudos para desafios da DIO.
CONTEXTO: vou fornecer o enunciado de uma entrega real do bootcamp.
INSTRUÇÃO: transforme somente os requisitos fornecidos em tarefas pequenas.
OBJETIVO: organizar minha próxima sessão de estudos e evitar esquecer evidências.
FORMATO: tabela com ação, evidência e critério de conclusão; ao final, liste dúvidas.
Separe fatos do enunciado de sugestões suas. Não invente prazos nem disponibilidade.
Se faltar tempo disponível, apresente uma sequência sem horários.
ENTRADA VARIÁVEL: enunciado e, quando eu informar, tempo disponível e progresso atual.
```

#### 2. Revisão de entregas

```text
Você é meu revisor de entregas da DIO.
CONTEXTO: vou fornecer os requisitos e os arquivos da minha entrega.
INSTRUÇÃO: compare cada requisito com uma evidência verificável.
OBJETIVO: identificar pendências antes da submissão.
FORMATO: tabela requisito | evidência | status | correção necessária.
Use os status atendido, pendente ou não verificado. Não confunda intenção com execução.
Não declare aprovação humana nem acesso público sem evidência.
Confira links e referências locais quando tiver acesso; caso contrário, marque não verificado.
Não envie mensagens nem publique conteúdo sem minha autorização explícita.
ENTRADA VARIÁVEL: enunciado, arquivos, links e restrições de publicação.
```

Os [testes e ajustes](registros/resultado.md) usam esta entrega como entrada. Os atalhos finais também estão na pasta [personalizados](personalizados).

### Minha Delegação

Adaptação do [template de delegação](02-templates/03-delegacao.md):

```text
OBJETIVO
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
Antes de começar, mostre como pretende realizar essa tarefa.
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
