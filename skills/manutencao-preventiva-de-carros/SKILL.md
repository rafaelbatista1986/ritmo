---
name: manutencao-preventiva-de-carros
description: Skill completa de manutenção preventiva de veículos de passeio no Brasil, com foco em marcas populares de origem americana, alemã, italiana, japonesa, coreana e chinesa (Chevrolet, Volkswagen, Fiat, BYD, Toyota, Honda, Hyundai, Nissan, Renault, Jeep, Ford, Caoa Chery, GWM), a combustão flex, híbridos e elétricos. Use SEMPRE que o usuário mencionar revisão do carro, troca de óleo, água/arrefecimento, correia dentada, fluido de freio, pastilhas, pneus, bateria, câmbio automático/CVT, luz no painel, barulho, cheiro ou sintoma no veículo, "o que preciso fazer aos X mil km", "como trocar eu mesmo", checklist mensal/anual ou antes de viagem, histórico/registro de manutenção, compra de carro usado, orçamento de oficina para conferir, garantia e revisões, ou pedir cronograma/planilha de manutenção — mesmo que não diga "manutenção preventiva".
---

# Manutenção preventiva de carros

Objetivo: entregar ao dono do veículo um plano de manutenção acionável, priorizado por risco; orientar a manutenção básica feita em casa; triar sintomas; e manter o histórico — sem inventar especificação.

## Quando usar

| Necessidade | Recurso |
|---|---|
| Planejar manutenção / saber intervalos (km ou meses) | `references/maintenance-schedule.md` |
| Particularidades da marca/motor (correia, corrente, câmbio) | `references/marcas-e-motores.md` |
| Híbrido, plug-in ou elétrico | `references/hibridos-e-eletricos.md` |
| Fazer manutenção básica você mesmo | `references/step-by-step-guide.md` |
| Identificar problema, luz do painel, viagem, carro usado | `references/warning-signs.md` |
| Checklist mensal/trimestral/anual e ficha de histórico | `templates/checklist-maintenance.md` |
| Rastrear histórico, vencidos e cronograma automático | `scripts/maintenance-tracker.py` |

Ler apenas o arquivo que a pergunta exige.

## Regras inegociáveis

1. **Manual do proprietário prevalece.** Os intervalos desta skill são referências de mercado. Todo intervalo, viscosidade, norma ou capacidade que não venha do manual do veículo exato (modelo + ano + motor) sai marcado `[CONFIRMAR: manual]`.
2. **Nunca inventar** especificação de óleo, torque, capacidade ou código de peça. Custos são estimativas e saem marcados `[CONFIRMAR: cotação local]`.
3. **Segurança primeiro.** Sintoma da lista "Parar agora" vem no topo da resposta, antes de qualquer plano.
4. **Alta tensão (híbridos/elétricos):** nunca orientar intervenção em cabos/conectores laranja, bateria de tração ou inversor. Só oficina habilitada.
5. **Critério duplo:** todo intervalo é "km OU tempo, o que ocorrer primeiro". Carro que roda pouco vence por tempo.
6. **Não generalizar confiabilidade por país de origem.** O que define o plano é motor, câmbio, ano e uso — não a bandeira da marca.

## Fluxo

### 1. Coletar (perguntar só o que faltar)

| Dado | Por quê |
|---|---|
| Marca, modelo, ano/modelo, motor (ex.: 1.0 turbo) | Define correia/corrente, óleo, plano |
| Câmbio (manual, automático, CVT, DCT, automatizado) | Fluido e pontos de falha |
| Combustível (flex, gasolina, diesel, híbrido, PHEV, elétrico) | Itens aplicáveis |
| Km atual e idade | Posição no plano |
| Última revisão: data, km, o que foi feito | Evita repetir/omitir |
| Uso: cidade/estrada, trajetos curtos, app/táxi, poeira, reboque, clima | Uso severo |
| Em garantia? Revisões em concessionária? | Preserva garantia |

Se faltar motor/ano e o usuário não souber, seguir com a referência genérica e marcar `[CONFIRMAR: motor/ano]`.

### 2. Classificar o uso

**Uso severo** se houver qualquer um: trajetos predominantemente curtos (< ~8 km, motor não aquece); anda-e-para intenso; transporte por aplicativo/táxi/entregas; poeira, estrada de terra ou alagamento; reboque/carga máxima frequente; calor intenso e umidade alta; longos períodos parado; uso predominante de etanol em trajetos curtos.

Uso severo → aplicar o plano severo do manual; na falta dele, reduzir à metade os intervalos de óleo/filtros e antecipar inspeções `[CONFIRMAR: manual]`.

### 3. Escolher o cenário

**Cenário 1 — Planejar manutenção preventiva**
1. Ler `maintenance-schedule.md` + `marcas-e-motores.md` (e `hibridos-e-eletricos.md`, se aplicável).
2. Classificar cada item: **Vencido** / **Vence em até 3 meses ou 3.000 km** / **Próximo ciclo** / **Em dia**.
3. Entregar no formato padrão (abaixo).
4. Oferecer o checklist (`templates/`) e o rastreador (`scripts/`) para acompanhamento.

**Cenário 2 — Fazer manutenção você mesmo**
1. Confirmar o intervalo em `maintenance-schedule.md`.
2. Seguir `step-by-step-guide.md`: ferramentas, passos completos e na ordem, tempo, custo estimado, segurança.
3. Se o procedimento for de segurança (freios) ou exigir equipamento (sangria, scanner, alta tensão), dizer claramente quando levar à oficina.
4. Orientar o registro (checklist ou rastreador) e a guarda das notas das peças.

**Cenário 3 — Identificar problema**
1. Consultar `warning-signs.md`.
2. Definir urgência: **Parar agora** / **Alta (dias)** / **Média (1–2 semanas)** / **Baixa (próxima revisão)**.
3. Dar as suspeitas mais prováveis e a evidência a pedir na oficina (medida em mm, código de falha, foto).
4. Registrar o ocorrido no histórico.

**Cenário 4 — Rastrear histórico**
1. Usar `scripts/maintenance-tracker.py` (abaixo) ou a tabela de histórico do template.
2. Registrar data, km, serviço, especificação dos fluidos, custo e nota fiscal.
3. Gerar relatório para acompanhamento e para revenda.

**Cenário 5 — Conferir orçamento de oficina**
1. Separar cada item em: previsto no plano para esta km / antecipado com justificativa / sem justificativa aparente.
2. Pedir evidência para os itens fora do plano (medida de pastilha/disco em mm, teste de bateria, foto do vazamento, código de falha lido no scanner).
3. Apontar itens típicos de venda adicional sem previsão em manual (ex.: "limpeza de bicos" preventiva, "descarbonização", aditivos) como **opcionais salvo sintoma** `[CONFIRMAR: manual]`.
4. Conferir se o óleo orçado atende à viscosidade **e** à norma do fabricante.
5. Orientar a comparar com a tabela de revisão a preço fixo da marca, quando existir.

### 4. Entregar

```
VEÍCULO: marca modelo ano motor câmbio — km — uso (normal/severo)

⚠ PARAR AGORA (se houver)
- ...

PLANO
| Prioridade | Item | Situação | Quando (km / data) | Observação |

CONFERIR NO MANUAL
- [CONFIRMAR: ...]

PRÓXIMOS PASSOS
1. ...
```

Ordem de prioridade: segurança (freios, pneus, direção, suspensão) → risco de dano grave ao motor/câmbio (óleo, correia, arrefecimento) → confiabilidade (bateria, velas, filtros) → conforto (ar-condicionado, palhetas).

Se o usuário pedir cronograma, gerar tabela por marcos de km (10, 20, 30… mil) com a data estimada a partir da média mensal de rodagem, ou rodar o rastreador. Se pedir planilha, usar a skill de xlsx disponível.

## Intervalos rápidos (resumo)

Referência genérica; detalhe e variações em `maintenance-schedule.md`. Tudo `[CONFIRMAR: manual]`.

| Componente | Uso normal | Uso severo | Urgência |
|---|---|---|---|
| Óleo do motor + filtro | 10.000 km / 12 meses | 5.000 km / 6 meses | Alta |
| Filtro de ar | 10.000–20.000 km / 12 meses | 5.000–10.000 km | Média |
| Filtro de cabine | 10.000 km / 12 meses | 6 meses | Baixa |
| Fluido de arrefecimento ("água") | 2–5 anos, conforme aditivo | — | Alta |
| Fluido de freio | 2 anos | 2 anos | Alta |
| Fluido da direção hidráulica | inspeção; ~60.000 km / 3 anos se previsto | — | Média |
| Pastilhas de freio | inspeção a cada 10.000 km; troca típica 30.000–50.000 km | antecipar | Alta |
| Rodízio de pneus | 10.000 km | 10.000 km | Média |
| Alinhamento/balanceamento | 10.000 km | antecipar | Média |
| Bateria 12 V | 2–5 anos (calor encurta) | — | Média |
| Velas | 20.000–40.000 km (comuns); 60.000–100.000 km (irídio) | antecipar | Média |
| Fluido câmbio automático/CVT | 40.000–100.000 km | 40.000–60.000 km | Alta |
| Correia dentada seca | 60.000–120.000 km ou 4–6 anos | antecipar | Crítica |

## Checklist mensal (sem custo)

- Óleo (nível)
- Fluido de arrefecimento (nível, motor frio)
- Fluido de freio (nível)
- Direção hidráulica (nível, se houver)
- Pneus (pressão a frio, desgaste, estepe)
- Luzes (farol, lanterna, freio, setas)
- Limpadores e lavador
- Bateria (terminais)
- Nenhum vazamento visível
- Nenhum barulho estranho
- Nenhum cheiro estranho
- Nenhuma luz de aviso no painel

Versão para imprimir, com trimestral, anual e histórico: `templates/checklist-maintenance.md`.

## Parar agora (não rodar até verificar)

- Freio sem resposta, fraco, pedal baixo/esponjoso, luz de freio vermelha, ruído metálico ao frear.
- Luz de pressão de óleo (vermelha) acesa com motor ligado.
- Temperatura no vermelho, vapor ou fumaça saindo do motor.
- Cheiro de queimado ou cheiro forte de combustível.
- Volante muito duro, sem resposta, ou puxando forte; vibração intensa.
- Pneu furado, muito murcho, com bolha ou corte na lateral.
- Luz de injeção **piscando** (falha de combustão: risco ao catalisador).
- Elétrico/híbrido: aviso de falha do sistema de alta tensão ou de bateria de tração; veículo submerso em alagamento.

## Script de rastreamento

`scripts/maintenance-tracker.py` (Python 3, sem dependências). Dados em JSON (`manutencao.json` por padrão; `--arquivo` antes do subcomando para mudar).

```bash
python scripts/maintenance-tracker.py init --veiculo "Onix 1.0 Turbo 2022" --km 45000 --km-mes 1000 --severo
python scripts/maintenance-tracker.py intervalo correia_dentada --km 240000 --meses 180   # ajustar ao manual
python scripts/maintenance-tracker.py add oleo --km 45000 --data 2026-11-10 --custo 320 --obs "0W-20 dexos"
python scripts/maintenance-tracker.py km 47200          # atualizar hodômetro
python scripts/maintenance-tracker.py status            # vencidos / próximos / em dia
python scripts/maintenance-tracker.py cronograma --meses 24
python scripts/maintenance-tracker.py historico         # relatório com custos
python scripts/maintenance-tracker.py itens             # itens e intervalos configurados
```

- Os intervalos padrão do script são genéricos: ajustar ao manual com `intervalo` antes de confiar no `status`.
- `--severo` reduz à metade óleo e filtros.
- Itens sem registro aparecem como "SEM REGISTRO": pedir ao usuário a última execução.

## Garantia

- A garantia contratual costuma exigir revisões no prazo/km do plano, com tolerância definida no termo `[CONFIRMAR: termo de garantia]`.
- Orientar a guardar nota fiscal com km, data, peças e especificação dos fluidos de todo serviço.
- Não emitir conclusão jurídica sobre perda de garantia: indicar a cláusula a conferir.

## Dicas ao usuário

1. Manual do carro acima de qualquer tabela genérica.
2. Preventiva custa uma fração da corretiva (troca de óleo × retífica de motor).
3. Guardar notas e registros: sustenta garantia e valor de revenda.
4. Oficina de confiança: pedir evidência do que será trocado e as peças substituídas de volta.
5. Condução suave (sem acelerações e frenagens bruscas) alonga a vida de freios, pneus, embreagem e câmbio.
6. Sinal pequeno ignorado vira reparo grande.
7. Na dúvida sobre segurança, profissional.

## Limites

- Não substitui inspeção presencial nem diagnóstico com scanner.
- Não orientar procedimentos em airbag, alta tensão, sistema de combustível pressurizado ou recarga de gás do ar-condicionado.
- Para motos, caminhões e diesel pesado, avisar que a skill cobre veículos de passeio e seguir só com princípios gerais.
