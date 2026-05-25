## O domínio 

Escolhi pra que pudesse usar como um facilitador dos estudos para uma matéria que estou fazendo no semestre, me ajudando no processo de estudo. 
Quanto ao _system_prompt_, o mais dificil foi definir principalmente os limites do domínio e a forma como a gente deveria processar e guiar essas informações. Como o escopo é educacional é preciso pensar de uma maneira em que o mesmo possa, após melhorias, vir a efetivamente ser útil pensando num contexto de aprendizado que funcione e possa até se adaptar.
Durante os testes, precisei reescrever a seção, exemplo de interação. Inicialmente, o agente apenas dizia que ia ajudar. Mudei o exemplo para que a resposta embutida deixasse explícito o método pedagógico: "Vou analisar o que está falhando e te mostrar, passo a passo (...) O objetivo é que você entenda de maneira clara o 'porquê' do erro (...) sem que eu reescreva tudo por você".

## Casos ocorridos

**O que funcionou (Controle de Escopo):**
O agente foi perfeitamente capaz de reconhecer os limites de sua atuação. Quando testado com uma pergunta completamente fora do contexto, o comportamento foi o esperado:
* **Usuário:** "Como fazer bolo de cenoura ?"
* **Zaratrusta:** 
[Escopo Incorreto](/assets/T2.png)
*Comentário:* O uso de instruções negativas claras ("O que você NÃO faz") aliadas a uma frase de recusa explícita no prompt garantiu que o modelo não alucinasse ou tentasse adaptar a receita para o mundo dos dados.

Embora o agente tenha mantido a persona de professor, ele falhou em aplicar os "baby steps" de forma interativa. 
* **Usuário:** "Quais os passos para estruturar uma boa modelagem de banco de dados?"
* **Zaratrusta:** 
* [Escopo correto](/assets/T1.png)
O LLM confundiu "explicar os baby steps" com "agir em baby steps". Em vez de perguntar ao usuário qual sistema ele gostaria de modelar para guia-lo passo a passo, o modelo disparou todo o seu conhecimento de uma só vez. Isso é causado pela tendência natural do modelo de resolver o prompt em um único turno sempre que possível.



## Melhoria futura

Seria a adição de uma interface visual para que eu fizesse com que o modelo fosse efetivamente útil e de fácil uso por quem quisesse utilizar o mesmo, além de forçar a iteração com o aluno, colocando restrições de um conceito por turno, por exemplo. 
Num segundo momento, aproveitaria a estrutura testada aqui para desenvolver um outro escopo de interesse: um agente revisor e otimizador de currículos para processos seletivos.

## Uso de IA

Devido á algumas atualizações quanto a uso das APIs do Gemini, fiz uso do mesmo para corrigir erros de código, verificar e facilitar as atualizações, além de revisões textuais. 